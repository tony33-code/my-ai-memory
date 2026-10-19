$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
$composeFile = Join-Path $projectRoot 'deploy/lightrag/compose.yaml'
$runtimeDir = Join-Path $projectRoot 'storage/runtime'
[IO.Directory]::CreateDirectory($runtimeDir) | Out-Null

function Invoke-Docker {
    param([string[]]$Arguments)
    $ErrorActionPreference = 'Continue'
    & docker @Arguments
    if ($LASTEXITCODE -ne 0) { throw 'Docker download failed; see download.err.log.' }
}

try {
    [IO.File]::WriteAllText((Join-Path $runtimeDir 'download-status.txt'), 'Downloading images and models')
    Invoke-Docker -Arguments @('compose','-f',$composeFile,'pull')
    Invoke-Docker -Arguments @('compose','-f',$composeFile,'up','-d','ollama')
    $settings = @{}
    foreach ($line in [IO.File]::ReadAllLines((Join-Path $projectRoot 'deploy/lightrag/.env'))) {
        if ($line -match '^([A-Z_]+)=(.*)$') { $settings[$matches[1]] = $matches[2].Trim().Trim('"', "'") }
    }
    foreach ($model in @($settings['EMBEDDING_MODEL'])) {
        if ($model -notmatch '^[A-Za-z0-9_.:/-]+$') { throw 'Invalid model name in .env.' }
        Write-Output "Downloading model: $model"
        Invoke-Docker -Arguments @('compose','-f',$composeFile,'exec','-T','ollama','ollama','pull',$model)
    }
    [IO.File]::WriteAllText((Join-Path $runtimeDir 'download-status.txt'), 'Complete: images and models downloaded; ready to start LightRAG')
    [IO.File]::WriteAllText((Join-Path $runtimeDir 'download.complete'), [DateTimeOffset]::Now.ToString('o'))
} catch {
    [IO.File]::WriteAllText((Join-Path $runtimeDir 'download-status.txt'), ('Failed: ' + $_.Exception.Message))
    Write-Error $_
    exit 1
}
