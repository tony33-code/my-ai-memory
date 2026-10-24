$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot

function Get-ProjectUv {
    $systemUv = Get-Command uv -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($systemUv) { return $systemUv.Source }

    $toolDirectory = Join-Path $projectRoot '.tools'
    $uvExe = Join-Path $toolDirectory 'uv.exe'
    if (Test-Path -LiteralPath $uvExe) {
        & $uvExe --version 2>$null | Out-Null
        if ($LASTEXITCODE -eq 0) { return $uvExe }
    }

    $uvVersion = '0.13.4'
    $architecture = $env:PROCESSOR_ARCHITEW6432
    if (-not $architecture) { $architecture = $env:PROCESSOR_ARCHITECTURE }
    switch -Regex ($architecture) {
        '^ARM64$' { $target = 'aarch64-pc-windows-msvc'; break }
        '^x86$' { $target = 'i686-pc-windows-msvc'; break }
        default { $target = 'x86_64-pc-windows-msvc' }
    }

    New-Item -ItemType Directory -Path $toolDirectory -Force | Out-Null
    $downloadDirectory = Join-Path $toolDirectory 'uv-download'
    New-Item -ItemType Directory -Path $downloadDirectory -Force | Out-Null
    $archiveName = "uv-$target.zip"
    $baseUrl = "https://releases.astral.sh/github/uv/releases/download/$uvVersion"
    $archivePath = Join-Path $downloadDirectory $archiveName
    $checksumPath = "$archivePath.sha256"
    $extractPath = Join-Path $downloadDirectory 'extract'

    try {
        Write-Host "Downloading uv $uvVersion for $architecture..."
        Invoke-WebRequest -Uri "$baseUrl/$archiveName" -OutFile $archivePath -UseBasicParsing
        Invoke-WebRequest -Uri "$baseUrl/$archiveName.sha256" -OutFile $checksumPath -UseBasicParsing
        $expectedHash = ((Get-Content -LiteralPath $checksumPath -Raw).Trim() -split '\s+')[0].ToLowerInvariant()
        $sha256 = [Security.Cryptography.SHA256]::Create()
        try {
            $archiveStream = [IO.File]::OpenRead($archivePath)
            try {
                $actualHash = [BitConverter]::ToString($sha256.ComputeHash($archiveStream)).Replace('-', '').ToLowerInvariant()
            } finally {
                $archiveStream.Dispose()
            }
        } finally {
            $sha256.Dispose()
        }
        if ($actualHash -ne $expectedHash) { throw 'uv 下载包 SHA256 校验失败。' }

        if (Test-Path -LiteralPath $extractPath) {
            Remove-Item -LiteralPath $extractPath -Recurse -Force
        }
        Expand-Archive -LiteralPath $archivePath -DestinationPath $extractPath -Force
        $downloadedUv = Get-ChildItem -LiteralPath $extractPath -Filter 'uv.exe' -File -Recurse | Select-Object -First 1
        if (-not $downloadedUv) { throw 'uv 下载包中没有 uv.exe。' }
        Copy-Item -LiteralPath $downloadedUv.FullName -Destination $uvExe -Force
    } finally {
        if (Test-Path -LiteralPath $downloadDirectory) {
            Remove-Item -LiteralPath $downloadDirectory -Recurse -Force
        }
    }
    return $uvExe
}

try {
    $uvExe = Get-ProjectUv
    $venvDirectory = Join-Path $projectRoot '.venv'
    $pythonExe = Join-Path $venvDirectory 'Scripts/python.exe'
    $recreateEnvironment = $true
    if (Test-Path -LiteralPath $pythonExe) {
        $pythonVersion = & $pythonExe -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2>$null
        $recreateEnvironment = ($LASTEXITCODE -ne 0 -or $pythonVersion.Trim() -ne '3.12')
    }

    & $uvExe python install 3.12
    if ($LASTEXITCODE -ne 0) { throw '无法安装项目需要的 Python 3.12。' }

    if ($recreateEnvironment) {
        Write-Host 'Creating the project Python environment...'
        & $uvExe venv --python 3.12 $venvDirectory --clear
        if ($LASTEXITCODE -ne 0) { throw '无法创建 .venv。' }
    }

    $lockFile = Join-Path $projectRoot 'requirements.lock.txt'
    if (-not (Test-Path -LiteralPath $lockFile)) { throw '缺少 requirements.lock.txt，无法复现 Python 依赖。' }
    & $uvExe pip sync --python $pythonExe $lockFile
    if ($LASTEXITCODE -ne 0) { throw 'Python 依赖安装失败。' }
    & $pythonExe -c "import yaml, trafilatura, gallery_dl, mcp"
    if ($LASTEXITCODE -ne 0) { throw 'Python 依赖导入检查失败。' }
    Write-Host 'Python 3.12 environment is ready.'
} catch {
    Write-Error $_
    exit 1
}
