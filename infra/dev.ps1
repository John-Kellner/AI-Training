# Lokaler Start ohne Container (E-019, E-020): jeder Baustein einzeln, nativ auf dem Rechner.
# Voraussetzungen: Python 3.12 mit backend\.venv, Node 22 mit frontend\node_modules,
# portables PostgreSQL in .tools\pgsql (siehe infra\README.md).
#
# Aufruf aus dem Repo-Wurzelordner:
#   powershell -ExecutionPolicy Bypass -File infra\dev.ps1 db start|stop|status
#   powershell -ExecutionPolicy Bypass -File infra\dev.ps1 backend     # Vordergrund, Port 8000
#   powershell -ExecutionPolicy Bypass -File infra\dev.ps1 frontend    # Vordergrund, Port 5173, /api -> 8000
#   powershell -ExecutionPolicy Bypass -File infra\dev.ps1 alle        # db starten, Backend und Frontend in eigenen Fenstern
#   powershell -ExecutionPolicy Bypass -File infra\dev.ps1 status

param(
    [ValidateSet('db', 'backend', 'frontend', 'alle', 'status')]
    [string]$Baustein = 'status',
    [ValidateSet('start', 'stop', 'status')]
    [string]$Aktion = 'status'
)

$ErrorActionPreference = 'Stop'
$Root    = Split-Path $PSScriptRoot -Parent
$DbSkript = Join-Path $PSScriptRoot 'dev-db.ps1'
$Backend  = Join-Path $Root 'backend'
$Frontend = Join-Path $Root 'frontend'

$EnvFile = Join-Path $PSScriptRoot '.env'
if (-not (Test-Path $EnvFile)) { $EnvFile = Join-Path $PSScriptRoot '.env.example' }
$Cfg = @{}
foreach ($Zeile in Get-Content $EnvFile) {
    if ($Zeile -match '^\s*([A-Z_]+)=(.*)$') { $Cfg[$Matches[1]] = $Matches[2].Trim() }
}
$Port = $Cfg['POSTGRES_PORT']
if (-not $Port) { $Port = '5432' }
$DatabaseUrl = "postgresql://$($Cfg['POSTGRES_USER']):$($Cfg['POSTGRES_PASSWORD'])@localhost:$Port/$($Cfg['POSTGRES_DB'])"

function Test-Port([int]$P) {
    $c = New-Object System.Net.Sockets.TcpClient
    try { $c.Connect('127.0.0.1', $P); return $true } catch { return $false } finally { $c.Close() }
}

function Start-Backend {
    $Py = Join-Path $Backend '.venv\Scripts\python.exe'
    if (-not (Test-Path $Py)) { throw "backend\.venv fehlt. Einrichtung siehe infra\README.md." }
    $env:DATABASE_URL = $DatabaseUrl
    Set-Location $Backend
    & $Py -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
}

function Start-Frontend {
    if (-not (Test-Path (Join-Path $Frontend 'node_modules'))) { throw "frontend\node_modules fehlt. Erst 'npm ci' in frontend ausfuehren." }
    Set-Location $Frontend
    & npm run dev
}

switch ($Baustein) {
    'db'       { & powershell -NoProfile -ExecutionPolicy Bypass -File $DbSkript $Aktion }
    'backend'  { Start-Backend }
    'frontend' { Start-Frontend }
    'alle' {
        & powershell -NoProfile -ExecutionPolicy Bypass -File $DbSkript start
        $Self = $MyInvocation.MyCommand.Path
        Start-Process powershell -ArgumentList '-NoExit', '-ExecutionPolicy', 'Bypass', '-File', "`"$Self`"", 'backend'
        Start-Process powershell -ArgumentList '-NoExit', '-ExecutionPolicy', 'Bypass', '-File', "`"$Self`"", 'frontend'
        Write-Host 'Backend: http://localhost:8000/api/health  Frontend: http://localhost:5173'
        Write-Host 'Beenden: Fenster mit Strg+C schliessen, danach: infra\dev.ps1 db stop'
    }
    'status' {
        Write-Host ("Datenbank  (Port {0}): {1}" -f $Port, $(if (Test-Port $Port) { 'laeuft' } else { 'aus' }))
        Write-Host ("Backend    (Port 8000): {0}" -f $(if (Test-Port 8000) { 'laeuft' } else { 'aus' }))
        Write-Host ("Frontend   (Port 5173): {0}" -f $(if (Test-Port 5173) { 'laeuft' } else { 'aus' }))
    }
}
