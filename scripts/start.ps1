param([switch]$Open)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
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
    $setupScript = Join-Path $PSScriptRoot 'setup.ps1'
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $setupScript
    if ($LASTEXITCODE -ne 0) { throw 'Python environment setup failed.' }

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
    if ($LASTEXITCODE -ne 0) { throw 'Could not refresh the knowledge viewer. Check card metadata and graph evidence.' }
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
    $viewerUrl = 'http://127.0.0.1:8762'
    $viewerReady = $false
    try {
        $viewerStatus = Invoke-RestMethod -Uri "$viewerUrl/api/health" -TimeoutSec 2
        $viewerReady = $viewerStatus.status -eq 'ready' -and $viewerStatus.viewer -eq $true -and $viewerStatus.api_version -eq 6
    } catch { }
    if (-not $viewerReady) {
        if ($viewerStatus -and $viewerStatus.viewer -eq $true) {
            try {
                Invoke-RestMethod -Uri "$viewerUrl/api/shutdown" -Method Post -ContentType 'application/json' -Body '{}' -TimeoutSec 3 | Out-Null
                for ($attempt = 0; $attempt -lt 20; $attempt++) {
                    Start-Sleep -Milliseconds 500
                    try { Invoke-RestMethod -Uri "$viewerUrl/api/health" -TimeoutSec 1 | Out-Null } catch { break }
                }
            } catch { }
        }
        $stdout = Join-Path $projectRoot 'storage/viewer-server.stdout.log'
        $stderr = Join-Path $projectRoot 'storage/viewer-server.stderr.log'
        Start-Process -FilePath $python -ArgumentList @('scripts/viewer_server.py') -WorkingDirectory $projectRoot -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr | Out-Null
        for ($attempt = 0; $attempt -lt 20; $attempt++) {
            Start-Sleep -Milliseconds 500
            try {
                $viewerStatus = Invoke-RestMethod -Uri "$viewerUrl/api/health" -TimeoutSec 2
                if ($viewerStatus.status -eq 'ready' -and $viewerStatus.viewer -eq $true -and $viewerStatus.api_version -eq 6) { $viewerReady = $true; break }
            } catch { }
        }
    }
    if (-not $viewerReady) { throw 'Knowledge viewer did not become ready. Check storage/viewer-server.stderr.log.' }
    Write-Host 'My AI Memory API is ready: http://127.0.0.1:9621'
    Write-Host "Knowledge viewer is ready: $viewerUrl"
    if ($Open) {
        Set-Clipboard -Value $settings['LIGHTRAG_API_KEY']
        Write-Host 'The local API key is copied. Paste it into the API Key field if the page asks.'
        Start-Process $viewerUrl
    }
} catch {
    Write-Error $_
    exit 1
}
