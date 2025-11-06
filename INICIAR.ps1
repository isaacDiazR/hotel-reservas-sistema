# Script de Inicio Rápido - Sistema de Reservas de Hotel
# PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  SISTEMA DE RESERVAS DE HOTEL" -ForegroundColor Cyan
Write-Host "  Iniciando componentes..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "[1/6] Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion encontrado" -ForegroundColor Green
} catch {
    Write-Host "✗ Python no encontrado. Por favor instala Python 3.8+" -ForegroundColor Red
    exit 1
}

# Instalar dependencias
Write-Host "`n[2/6] Verificando dependencias..." -ForegroundColor Yellow
if (Test-Path "requirements.txt") {
    Write-Host "Instalando dependencias desde requirements.txt..." -ForegroundColor Gray
    pip install -r requirements.txt --quiet
    Write-Host "✓ Dependencias instaladas" -ForegroundColor Green
} else {
    Write-Host "✗ requirements.txt no encontrado" -ForegroundColor Red
}

# Inicializar base de datos
Write-Host "`n[3/6] Inicializando base de datos..." -ForegroundColor Yellow
if (Test-Path "data\hotel.db") {
    Write-Host "Base de datos ya existe. Saltando inicialización." -ForegroundColor Gray
    Write-Host "Para recrear, elimina data\hotel.db y ejecuta: python backend\init_db.py" -ForegroundColor Gray
} else {
    python backend\init_db.py
    Write-Host "✓ Base de datos inicializada" -ForegroundColor Green
}

# Ejecutar simulación de métricas (opcional)
Write-Host "`n[4/6] ¿Deseas ejecutar la simulación de 5 días de métricas? (s/n): " -ForegroundColor Yellow -NoNewline
$respuesta = Read-Host

if ($respuesta -eq "s" -or $respuesta -eq "S") {
    Write-Host "Ejecutando simulación..." -ForegroundColor Gray
    python simulacion_5_dias.py
    Write-Host "✓ Simulación completada" -ForegroundColor Green
} else {
    Write-Host "⊘ Simulación omitida" -ForegroundColor Gray
}

# Iniciar servidor backend
Write-Host "`n[5/6] Iniciando servidor backend..." -ForegroundColor Yellow
Write-Host "El servidor se iniciará en: http://localhost:8000" -ForegroundColor Cyan
Write-Host "API Docs disponibles en: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""

Start-Job -ScriptBlock {
    Set-Location $using:PWD
    cd backend
    python main.py
} -Name "BackendServer"

Start-Sleep -Seconds 3

# Iniciar servidor frontend
Write-Host "`n[6/6] Iniciando servidor frontend..." -ForegroundColor Yellow
Write-Host "El frontend se iniciará en: http://localhost:8080" -ForegroundColor Cyan
Write-Host ""

Start-Job -ScriptBlock {
    Set-Location $using:PWD
    cd frontend
    python -m http.server 8080
} -Name "FrontendServer"

Start-Sleep -Seconds 2

# Resumen
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  ✓ SISTEMA INICIADO CORRECTAMENTE" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📡 SERVIDORES ACTIVOS:" -ForegroundColor White
Write-Host "  Backend API:  http://localhost:8000" -ForegroundColor Yellow
Write-Host "  API Docs:     http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host "  Frontend:     http://localhost:8080" -ForegroundColor Yellow
Write-Host ""
Write-Host "👤 USUARIOS DE PRUEBA:" -ForegroundColor White
Write-Host "  Email: admin@test.com | Password: admin123" -ForegroundColor Gray
Write-Host "  Email: juan@test.com  | Password: juan123" -ForegroundColor Gray
Write-Host ""
Write-Host "🛠️  COMANDOS ÚTILES:" -ForegroundColor White
Write-Host "  Ver logs backend:   Get-Job -Name BackendServer | Receive-Job" -ForegroundColor Gray
Write-Host "  Ver logs frontend:  Get-Job -Name FrontendServer | Receive-Job" -ForegroundColor Gray
Write-Host "  Detener todo:       Get-Job | Stop-Job; Get-Job | Remove-Job" -ForegroundColor Gray
Write-Host ""
Write-Host "Presiona ENTER para abrir el navegador..." -ForegroundColor Cyan
Read-Host

# Abrir navegador
Start-Process "http://localhost:8080"

Write-Host "`n✓ Navegador abierto. Los servidores seguirán corriendo en segundo plano." -ForegroundColor Green
Write-Host "Para detener los servidores, ejecuta: Get-Job | Stop-Job" -ForegroundColor Yellow
Write-Host ""
