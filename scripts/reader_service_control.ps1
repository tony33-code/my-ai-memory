function Stop-KnownReaderService {
    param(
        [Parameter(Mandatory = $true)][int]$Port,
        [Parameter(Mandatory = $true)][string]$PythonPath
    )

    $url = "http://127.0.0.1:$Port"
    try { $health = Invoke-RestMethod -Uri "$url/api/health" -TimeoutSec 2 }
    catch { return }

    if ($health.viewer -eq $true -or $health.producer -eq $true) {
        try { Invoke-RestMethod -Uri "$url/api/shutdown" -Method Post -ContentType 'application/json' -Body '{}' -TimeoutSec 3 | Out-Null }
        catch { }
    } elseif ($health.role -eq 'reader') {
        $python = [IO.Path]::GetFullPath($PythonPath)
        $listeners = @(Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue)
        foreach ($listener in $listeners) {
            $process = Get-CimInstance Win32_Process -Filter "ProcessId = $($listener.OwningProcess)" -ErrorAction SilentlyContinue
            $command = [string]$process.CommandLine
            $knownEntryPoint = $command -match '(?i)scripts[\\/]memory\.py.*reader\s+start|scripts[\\/]reader_server\.py'
            if (-not $process -or $process.ExecutablePath -ine $python -or -not $knownEntryPoint) {
                throw "Port $Port belongs to a reader service whose process could not be verified; it was left running."
            }
            Stop-Process -Id $process.ProcessId -Force
        }
    } else {
        return
    }

    for ($attempt = 0; $attempt -lt 20; $attempt++) {
        Start-Sleep -Milliseconds 250
        try { Invoke-RestMethod -Uri "$url/api/health" -TimeoutSec 1 | Out-Null }
        catch { return }
    }
    throw "Reader service on port $Port did not stop."
}

function Ensure-KnownReaderService {
    param(
        [Parameter(Mandatory = $true)][int]$Port,
        [Parameter(Mandatory = $true)][string]$PythonPath
    )

    $url = "http://127.0.0.1:$Port"
    $readerReady = $false
    try {
        $health = Invoke-RestMethod -Uri "$url/api/health" -TimeoutSec 2
        $readerReady = $health.status -eq 'ready' -and $health.role -eq 'reader'
    } catch { }

    if (-not $readerReady) {
        $launchReader = "import subprocess,sys; out=open('storage/reader-server.stdout.log','ab'); err=open('storage/reader-server.stderr.log','ab'); subprocess.Popen([sys.executable,'scripts/reader_server.py'],stdin=subprocess.DEVNULL,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW,close_fds=True)"
        & $PythonPath -c $launchReader
        if ($LASTEXITCODE -ne 0) { throw 'Could not start the knowledge reader process.' }
        for ($attempt = 0; $attempt -lt 20; $attempt++) {
            Start-Sleep -Milliseconds 500
            try {
                $health = Invoke-RestMethod -Uri "$url/api/health" -TimeoutSec 2
                if ($health.status -eq 'ready' -and $health.role -eq 'reader') { $readerReady = $true; break }
            } catch { }
        }
    }

    if (-not $readerReady) { throw 'Knowledge reader did not become ready. Check storage/reader-server.stderr.log.' }
    Write-Host "Knowledge reader is ready: $url"
}
