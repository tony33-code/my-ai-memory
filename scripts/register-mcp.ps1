$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$pythonExe = Join-Path $projectRoot '.venv/Scripts/python.exe'
$serverScript = Join-Path $projectRoot 'scripts/mcp_server.py'
if (-not (Test-Path -LiteralPath $pythonExe)) { throw 'Install requirements into .venv first.' }
& codex mcp add my_ai_memory --env PYTHONIOENCODING=utf-8 --env MEMORY_MCP_REVISION=2 -- $pythonExe $serverScript
if ($LASTEXITCODE -ne 0) { throw 'MCP registration failed.' }
Write-Host 'MCP registered. Reopen the Codex chat to load the new tools.'
