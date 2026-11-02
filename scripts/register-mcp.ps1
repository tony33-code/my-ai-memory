param([ValidateSet('producer', 'reader')][string]$Role = 'producer')
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$pythonExe = Join-Path $projectRoot '.venv/Scripts/python.exe'
$serverScript = Join-Path $projectRoot 'scripts/mcp_server.py'
$serverName = 'my_ai_memory'
if ($Role -eq 'reader') {
    $serverScript = Join-Path $projectRoot 'scripts/reader_mcp_server.py'
    $serverName = 'my_ai_memory_reader'
}
if (-not (Test-Path -LiteralPath $pythonExe)) { throw 'Install requirements into .venv first.' }
& codex mcp add $serverName --env PYTHONIOENCODING=utf-8 --env MEMORY_MCP_REVISION=3 -- $pythonExe $serverScript
if ($LASTEXITCODE -ne 0) { throw 'MCP registration failed.' }
Write-Host 'MCP registered. Reopen the Codex chat to load the new tools.'
