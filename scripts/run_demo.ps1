#!/usr/bin/env PowerShell
# Script para ejecutar prototipo funcional en Windows

Write-Host "=================================="
Write-Host "IASiOPS Prototype - Functional Demo"
Write-Host "=================================="
Write-Host ""

# Abrir dos terminales: una para API, otra para tests

Write-Host "[STEP 1] Instalando dependencias..." -ForegroundColor Cyan
python -m pip install flask requests --quiet

Write-Host "[STEP 2] Iniciando API en puerto 5000..." -ForegroundColor Cyan
Write-Host "API iniciando... espera 3 segundos" -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-Command", "cd '$PSScriptRoot\..' ; python app.py"

Start-Sleep -Seconds 3

Write-Host "[STEP 3] Ejecutando tests de prototipo..." -ForegroundColor Cyan
python "$PSScriptRoot\test_prototype.py"

Write-Host ""
Write-Host "✅ Demostración completada" -ForegroundColor Green
Write-Host ""
Write-Host "API seguirá corriendo. Para detener, cierra la ventana de la API."
Write-Host ""
