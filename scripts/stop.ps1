$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot

$lockPath = Join-Path $projectRoot 'storage/.memory.lock'
for ($attempt = 0; (Test-Path -LiteralPath $lockPath) -and $attempt -lt 1800; $attempt++) {
    Start-Sleep -Seconds 1
}
if (Test-Path -LiteralPath $lockPath) {
    Write-Error 'A knowledge update is still running; wait for it to finish before stopping services.'
    exit 1
}
. (Join-Path $PSScriptRoot 'reader_service_control.ps1')
$python = Join-Path $projectRoot '.venv/Scripts/python.exe'
Stop-KnownReaderService -Port 8763 -PythonPath $python
Stop-KnownReaderService -Port 8762 -PythonPath $python

& docker compose -f (Join-Path $projectRoot 'deploy/lightrag/compose.yaml') stop
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
