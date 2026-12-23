<#
.SYNOPSIS
    Start the local Doku V1 web client.

.DESCRIPTION
    Prepares the local Django service (virtual environment check, optional .env
    seeding, migrations), then runs the web-first client on a loopback address.
    The browser client is served by the local Django backend; no Node runtime is
    needed at run time.

.PARAMETER Port
    TCP port for the local web client (default 8000).

.PARAMETER HostAddress
    Loopback address to bind (default 127.0.0.1).

.PARAMETER SkipMigrate
    Skip running Django migrations before starting the server.

.PARAMETER SeedDemo
    Run the idempotent demo data seed before starting the server.

.PARAMETER NoBrowser
    Do not open the web client URL in the default browser.

.EXAMPLE
    .\scripts\start-doku.ps1

.EXAMPLE
    .\scripts\start-doku.ps1 -Port 8010 -SeedDemo
#>
[CmdletBinding()]
param(
    [int]$Port = 8000,
    [string]$HostAddress = "127.0.0.1",
    [switch]$SkipMigrate,
    [switch]$SeedDemo,
    [switch]$NoBrowser
)

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $RepoRoot ".venv\Scripts\python.exe"
$BackendDir = Join-Path $RepoRoot "apps\backend"
$ManagePy = Join-Path $BackendDir "manage.py"
$EnvFile = Join-Path $RepoRoot ".env"
$EnvExample = Join-Path $RepoRoot ".env.example"

if (-not (Test-Path -LiteralPath $Python)) {
    Write-Error "Python virtual environment not found at $Python. Create it with: python -m venv .venv; .\.venv\Scripts\python.exe -m pip install -e `".[dev,desktop,desktop-reload]`""
    exit 1
}
if (-not (Test-Path -LiteralPath $ManagePy)) {
    Write-Error "Django management entry point not found at $ManagePy. Run this script from a Doku repository checkout."
    exit 1
}

if (-not (Test-Path -LiteralPath $EnvFile)) {
    if (Test-Path -LiteralPath $EnvExample) {
        Copy-Item -LiteralPath $EnvExample -Destination $EnvFile
        Write-Host "Created .env from .env.example. Review DJANGO_SECRET_KEY before production-like use." -ForegroundColor Yellow
    } else {
        Write-Warning ".env and .env.example were not found; Django defaults will be used."
    }
}

Push-Location -LiteralPath $BackendDir
try {
    if (-not $SkipMigrate) {
        Write-Host "Applying database migrations..."
        & $Python $ManagePy migrate --noinput
        if ($LASTEXITCODE -ne 0) {
            throw "Database migrations failed with exit code $LASTEXITCODE."
        }
    }

    if ($SeedDemo) {
        Write-Host "Seeding demo data (idempotent)..."
        & $Python $ManagePy seed_demo
        if ($LASTEXITCODE -ne 0) {
            throw "Demo seed failed with exit code $LASTEXITCODE."
        }
    }

    $Url = "http://${HostAddress}:${Port}/"
    Write-Host "Starting Doku web client at $Url (Ctrl+C to stop)..."
    if (-not $NoBrowser) {
        Start-Job -ScriptBlock {
            param($TargetUrl)
            Start-Sleep -Seconds 2
            Start-Process $TargetUrl
        } -ArgumentList $Url | Out-Null
    }

    & $Python $ManagePy runserver "${HostAddress}:${Port}" --noreload
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
