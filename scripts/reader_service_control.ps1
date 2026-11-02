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
