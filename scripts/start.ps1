param([switch]$Open, [switch]$Log, [switch]$Producer)
$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
[Console]::OutputEncoding = New-Object Text.UTF8Encoding $false
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
if ($Log) {
    $logDirectory = Join-Path $projectRoot 'storage/startup-logs'
    New-Item -ItemType Directory -Path $logDirectory -Force | Out-Null
    $logPath = Join-Path $logDirectory ("start-{0}-{1}.log" -f (Get-Date -Format 'yyyyMMdd-HHmmss'), $PID)
    Write-Host "Startup log: $logPath"
    $arguments = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $PSCommandPath)
    if ($Open) { $arguments += '-Open' }
    if ($Producer) { $arguments += '-Producer' }
    $ErrorActionPreference = 'Continue'
    & powershell.exe @arguments 2>&1 | ForEach-Object { $_.ToString() } | Tee-Object -FilePath $logPath
    exit $LASTEXITCODE
}
$composeFile = Join-Path $projectRoot 'deploy/lightrag/compose.yaml'
$configFile = Join-Path $projectRoot 'deploy/lightrag/.env'
$python = Join-Path $projectRoot '.venv/Scripts/python.exe'

function Run-Docker {
    param([string[]]$Arguments)
    $ErrorActionPreference = 'Continue'
    & docker @Arguments
    if ($LASTEXITCODE -ne 0) { throw 'Docker command failed. See the message above.' }
}

function Test-DockerReady {
    $ErrorActionPreference = 'Continue'
    & docker info --format '{{.ServerVersion}}' 2>$null | Out-Null
    return ($LASTEXITCODE -eq 0)
}

try {
    $setupRequired = $Producer -or -not (Test-Path -LiteralPath $python -PathType Leaf)
    if (-not $setupRequired) {
        & $python -c 'import yaml' 2>$null
        $setupRequired = $LASTEXITCODE -ne 0
    }
    if ($setupRequired) {
        $setupScript = Join-Path $PSScriptRoot 'setup.ps1'
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $setupScript
        if ($LASTEXITCODE -ne 0) { throw 'Python environment setup failed.' }
    }

    if (-not $Producer) {
        & $python (Join-Path $projectRoot 'scripts/memory.py') reader status | Out-Null
        if ($LASTEXITCODE -ne 0) {
            throw 'No verified reader snapshot is available. Prepare one with scripts/memory.py reader prepare, or run start.cmd update to update the library.'
        }
        . (Join-Path $PSScriptRoot 'reader_service_control.ps1')
        Stop-KnownReaderService -Port 8763 -PythonPath $python
        $readerUrl = 'http://127.0.0.1:8763'
        $readerReady = $false
        try {
            $readerStatus = Invoke-RestMethod -Uri "$readerUrl/api/health" -TimeoutSec 2
            $readerReady = $readerStatus.status -eq 'ready' -and $readerStatus.role -eq 'reader'
        } catch { }
        if (-not $readerReady) {
            $launchReader = "import subprocess,sys; out=open('storage/reader-server.stdout.log','ab'); err=open('storage/reader-server.stderr.log','ab'); subprocess.Popen([sys.executable,'scripts/reader_server.py'],stdin=subprocess.DEVNULL,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW,close_fds=True)"
            & $python -c $launchReader
            if ($LASTEXITCODE -ne 0) { throw 'Could not start the knowledge reader process.' }
            for ($attempt = 0; $attempt -lt 20; $attempt++) {
                Start-Sleep -Milliseconds 500
                try {
                    $readerStatus = Invoke-RestMethod -Uri "$readerUrl/api/health" -TimeoutSec 2
                    if ($readerStatus.status -eq 'ready' -and $readerStatus.role -eq 'reader') { $readerReady = $true; break }
                } catch { }
            }
        }
        if (-not $readerReady) { throw 'Knowledge reader did not become ready. Check storage/reader-server.stderr.log.' }
        Write-Host "Knowledge reader is ready: $readerUrl"
        if ($Open) { Start-Process $readerUrl }
        exit 0
    }
    & $python (Join-Path $projectRoot 'scripts/storage_sync_index.py') verify
    if ($LASTEXITCODE -ne 0) { throw 'Original archive synchronization is incomplete. See the paths above and docs/tailscale-storage-sync.md.' }

    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        throw 'Git for Windows is required to restore archived repositories. Install it, then run start.cmd again.'
    }
    $ErrorActionPreference = 'Continue'
    & git lfs version 2>$null | Out-Null
    $lfsAvailable = $LASTEXITCODE -eq 0
    $ErrorActionPreference = 'Stop'
    if (-not $lfsAvailable) {
        throw 'Git LFS is required for complete repository archives. Install Git LFS, then run start.cmd again.'
    }
    & $python (Join-Path $projectRoot 'scripts/memory.py') restore-archives
    if ($LASTEXITCODE -ne 0) {
        throw 'Archive restoration is incomplete. Review the missing paths above, restore non-Git sources from backup, then run start.cmd again.'
    }

    if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
        throw 'Docker Desktop is required. Install it, then run start.cmd again.'
    }
    if (-not (Test-DockerReady)) {
        $desktopExe = Join-Path $env:ProgramFiles 'Docker/Docker/Docker Desktop.exe'
        if (-not (Test-Path -LiteralPath $desktopExe)) { throw 'Docker Desktop was not found.' }
        Start-Process -FilePath $desktopExe -WindowStyle Hidden
        $ready = $false
        for ($attempt = 0; $attempt -lt 45; $attempt++) {
            Start-Sleep -Seconds 2
            if (Test-DockerReady) { $ready = $true; break }
        }
        if (-not $ready) { throw 'Docker is still starting. Run start.cmd again after Docker is ready.' }
    }
    if (-not (Test-Path -LiteralPath $configFile)) {
        $buffer = New-Object byte[] 36
        $random = [Security.Cryptography.RandomNumberGenerator]::Create()
        try { $random.GetBytes($buffer) } finally { $random.Dispose() }
        $secret = [Convert]::ToBase64String($buffer).Replace('+','-').Replace('/','_').TrimEnd('=')
        $template = [IO.File]::ReadAllText((Join-Path $projectRoot 'deploy/lightrag/.env.example'))
        [IO.File]::WriteAllText($configFile, $template.Replace('replace-with-a-long-random-local-key', $secret), (New-Object Text.UTF8Encoding $false))
    }
    $settings = @{}
    foreach ($line in [IO.File]::ReadAllLines($configFile)) {
        if ($line -match '^([A-Z_]+)=(.*)$') { $settings[$matches[1]] = $matches[2].Trim().Trim('"', "'") }
    }
    if (-not $settings['LIGHTRAG_API_KEY'] -or $settings['LIGHTRAG_API_KEY'] -like 'replace-*') {
        throw 'Set LIGHTRAG_API_KEY in deploy/lightrag/.env to a private random key.'
    }
    Run-Docker -Arguments @('compose','-f',$composeFile,'up','-d','ollama')
    foreach ($model in @($settings['EMBEDDING_MODEL'])) {
        if ($model -notmatch '^[A-Za-z0-9_.:/-]+$') { throw 'Invalid model name in .env.' }
        $ErrorActionPreference = 'Continue'
        & docker compose -f $composeFile exec -T ollama ollama show $model 2>$null | Out-Null
        $modelExists = $LASTEXITCODE -eq 0
        $ErrorActionPreference = 'Stop'
        if (-not $modelExists) {
            Write-Host "Downloading local model: $model (first start only)"
            Run-Docker -Arguments @('compose','-f',$composeFile,'exec','-T','ollama','ollama','pull',$model)
        }
    }
    Run-Docker -Arguments @('compose','-f',$composeFile,'up','-d','lightrag')
    $ready = $false
    for ($attempt = 0; $attempt -lt 60; $attempt++) {
        try {
            $response = Invoke-RestMethod -Uri 'http://127.0.0.1:9621/health' -TimeoutSec 3
            if ($response.status -eq 'healthy') { $ready = $true; break }
        } catch { }
        Start-Sleep -Seconds 2
    }
    if (-not $ready) { throw 'LightRAG did not become ready. Check docker compose logs lightrag.' }
    & $python (Join-Path $projectRoot 'scripts/memory.py') graph
    if ($LASTEXITCODE -ne 0) { throw 'Could not refresh local graph data. Check card metadata and graph evidence.' }
    Write-Host 'Checking the local LightRAG index against processed knowledge cards...'
    & $python (Join-Path $projectRoot 'scripts/memory.py') sync --apply --wait
    if ($LASTEXITCODE -ne 0) { throw 'LightRAG index is not ready for the current cards. See memory.py status.' }
    & $python (Join-Path $projectRoot 'scripts/memory.py') reader prepare
    if ($LASTEXITCODE -ne 0) { throw 'Could not prepare the new reader snapshot; the previous snapshot remains active.' }
    $viewerScript = Join-Path $projectRoot 'scripts/viewer_server.py'
    if (-not (Test-Path -LiteralPath $viewerScript -PathType Leaf)) {
        throw 'Knowledge viewer source is missing: scripts/viewer_server.py.'
    }
    $signature = New-Object byte[] 16
    $sourceStream = [IO.File]::OpenRead($viewerScript)
    try { $signatureLength = $sourceStream.Read($signature, 0, $signature.Length) }
    finally { $sourceStream.Dispose() }
    if ($signatureLength -eq 16 -and [Text.Encoding]::ASCII.GetString($signature) -eq '%TSD-Header-###%') {
        throw 'scripts/viewer_server.py contains a TSD wrapper instead of readable Python source. This file is tracked by Git; restore its plaintext source from a trusted project revision. Python setup, LightRAG, and graph export are already ready; rerunning setup will not repair this file.'
    }
    . (Join-Path $PSScriptRoot 'reader_service_control.ps1')
    Stop-KnownReaderService -Port 8762 -PythonPath $python
    $producerUrl = 'http://127.0.0.1:8762'
    $producerReady = $false
    $producerStatus = $null
    try {
        $producerStatus = Invoke-RestMethod -Uri "$producerUrl/api/health" -TimeoutSec 2
        $producerReady = $producerStatus.status -eq 'ready' -and $producerStatus.producer -eq $true -and $producerStatus.api_version -eq 7
    } catch { }
    if (-not $producerReady) {
        $launchProducer = "import subprocess,sys; out=open('storage/producer-server.stdout.log','ab'); err=open('storage/producer-server.stderr.log','ab'); subprocess.Popen([sys.executable,'scripts/viewer_server.py','--port','8762'],stdin=subprocess.DEVNULL,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW,close_fds=True)"
        & $python -c $launchProducer
        if ($LASTEXITCODE -ne 0) { throw 'Could not start the producer management process.' }
        for ($attempt = 0; $attempt -lt 20; $attempt++) {
            Start-Sleep -Milliseconds 500
            try {
                $producerStatus = Invoke-RestMethod -Uri "$producerUrl/api/health" -TimeoutSec 2
                if ($producerStatus.status -eq 'ready' -and $producerStatus.producer -eq $true -and $producerStatus.api_version -eq 7) { $producerReady = $true; break }
            } catch { }
        }
    }
    if (-not $producerReady) { throw 'Producer service did not become ready. Check storage/producer-server.stderr.log.' }
    Write-Host 'Producer is ready; received lifecycle requests will be processed automatically.'
} catch {
    Write-Error $_
    exit 1
}
