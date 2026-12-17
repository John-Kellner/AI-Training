@echo off
rem Startet den Prototyp v4 unter http://localhost:8080 (noetig fuer App-Installation und Offline-Betrieb).
cd /d "%~dp0"
start "" http://localhost:8080/index.html
python -m http.server 8080 --bind 127.0.0.1
