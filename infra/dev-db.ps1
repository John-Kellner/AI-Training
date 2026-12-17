# Leichte Variante (E-018, E-019): portables PostgreSQL ohne Windows-Dienst und ohne Container,
# nur fuer schwache Rechner oder Rechner ohne Virtualisierung. Standard ist WSL2 + Podman (infra\README.md).
# Binaries: .tools\pgsql (PostgreSQL 16), Daten: .tools\pgdata, Log: .tools\pgdata.log
# Zugangsdaten aus infra\.env (falls vorhanden), sonst infra\.env.example (nur Platzhalter).
#
# Aufruf aus dem Repo-Wurzelordner:
#   powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 init     # einmalig
#   powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 start
#   powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 status
#   powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 psql
#   powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 stop
# Rueckbau: stop, danach Ordner .tools\pgsql und .tools\pgdata loeschen.

param(
    [ValidateSet('init', 'start', 'stop', 'status', 'psql')]
    [string]$Aktion = 'status'
)

$ErrorActionPreference = 'Stop'
$Root = Split-Path $PSScriptRoot -Parent
$Bin  = Join-Path $Root '.tools\pgsql\bin'
$Data = Join-Path $Root '.tools\pgdata'
$Log  = Join-Path $Root '.tools\pgdata.log'

if (-not (Test-Path (Join-Path $Bin 'pg_ctl.exe'))) {
    throw "PostgreSQL fehlt in $Bin. Einrichtung siehe infra\README.md."
}

$EnvFile = Join-Path $PSScriptRoot '.env'
if (-not (Test-Path $EnvFile)) { $EnvFile = Join-Path $PSScriptRoot '.env.example' }
$Cfg = @{}
foreach ($Zeile in Get-Content $EnvFile) {
    if ($Zeile -match '^\s*([A-Z_]+)=(.*)$') { $Cfg[$Matches[1]] = $Matches[2].Trim() }
}
$User = $Cfg['POSTGRES_USER']
$Db   = $Cfg['POSTGRES_DB']
$Pass = $Cfg['POSTGRES_PASSWORD']
$Port = $Cfg['POSTGRES_PORT']
if (-not $Port) { $Port = '5432' }

function Invoke-Pg([string]$Exe, [string[]]$Argumente) {
    & (Join-Path $Bin $Exe) @Argumente
    if ($LASTEXITCODE -ne 0) { throw "$Exe beendet mit Code $LASTEXITCODE" }
}

function Start-Db {
    Invoke-Pg 'pg_ctl.exe' @('-D', $Data, '-l', $Log, '-o', "-p $Port -c listen_addresses=localhost", '-w', 'start')
}

switch ($Aktion) {
    'init' {
        if (Test-Path $Data) { throw "$Data existiert bereits. Zum Neuaufsetzen erst stoppen und den Ordner loeschen." }
        $PwDatei = New-TemporaryFile
        try {
            Set-Content -Path $PwDatei -Value $Pass -NoNewline -Encoding ASCII
            Invoke-Pg 'initdb.exe' @('-D', $Data, '-U', $User, "--pwfile=$PwDatei", '-A', 'scram-sha-256', '-E', 'UTF8', '--no-locale')
        } finally {
            Remove-Item $PwDatei -Force
        }
        Start-Db
        $env:PGPASSWORD = $Pass
        Invoke-Pg 'createdb.exe' @('-h', 'localhost', '-p', $Port, '-U', $User, $Db)
        Write-Host "Datenbank '$Db' angelegt und gestartet (localhost:$Port)."
    }
    'start'  { Start-Db }
    'stop'   { Invoke-Pg 'pg_ctl.exe' @('-D', $Data, '-m', 'fast', '-w', 'stop') }
    'status' { & (Join-Path $Bin 'pg_ctl.exe') -D $Data status }
    'psql' {
        $env:PGPASSWORD = $Pass
        & (Join-Path $Bin 'psql.exe') -h localhost -p $Port -U $User -d $Db
    }
}
