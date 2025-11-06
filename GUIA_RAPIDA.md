# 🚀 GUÍA RÁPIDA DE USO

## Inicio Rápido (5 minutos)

### Opción 1: Script Automático (Recomendado)
```powershell
.\INICIAR.ps1
```

### Opción 2: Manual

#### Paso 1: Instalar dependencias
```powershell
pip install -r requirements.txt
```

#### Paso 2: Inicializar base de datos
```powershell
python backend\init_db.py
```

#### Paso 3: (Opcional) Generar métricas
```powershell
python simulacion_5_dias.py
```

#### Paso 4: Iniciar backend
```powershell
python backend\main.py
```

#### Paso 5: Iniciar frontend (en otra terminal)
```powershell
cd frontend
python -m http.server 8080
```

#### Paso 6: Abrir navegador
```
http://localhost:8080
```

---

## 📝 Credenciales de Prueba

| Email | Password | Descripción |
|-------|----------|-------------|
| admin@test.com | admin123 | Usuario administrador |
| juan@test.com | juan123 | Usuario regular |

---

## 🎯 Flujo de Uso del Sistema

### 1. REGISTRO / LOGIN
- Abre `http://localhost:8080`
- Usa credenciales de prueba O regístrate
- Después del login, accedes al panel principal

### 2. BUSCAR HABITACIONES
- Pestaña "🔍 Buscar Habitaciones"
- Selecciona:
  - Tipo: Simple / Doble / Suite
  - Fechas: Entrada y Salida
  - Número de huéspedes
- Click en "Buscar"
- Verás habitaciones disponibles con precios

### 3. HACER RESERVA
- En los resultados, click en "Reservar"
- Se crea la reserva automáticamente
- Aparecerá ventana para procesar pago

### 4. PAGAR
- Ingresa método de pago (Tarjeta/Efectivo/Transferencia)
- El sistema simula el pago (90% de éxito)
- Si es aprobado, recibes número de transacción
- La reserva cambia a estado "Confirmada"

### 5. VER MIS RESERVAS
- Pestaña "📅 Mis Reservas"
- Lista todas tus reservas con estados:
  - 🟡 **Pendiente**: Esperando pago
  - 🟢 **Confirmada**: Pagada y confirmada
  - 🔴 **Cancelada**: Cancelada por usuario
- Puedes cancelar reservas pendientes

### 6. VER MÉTRICAS
- Pestaña "📊 Métricas del Sistema"
- Visualiza:
  - Dashboard completo de testing
  - Semáforos de estado (VERDE/AMARILLO/ROJO)
  - Gráficos de tendencias
  - Reporte completo
- **Nota**: Debes ejecutar `simulacion_5_dias.py` primero

---

## 🏨 Catálogo de Habitaciones

### Habitaciones Simple
- **101**: $500/noche - Vista ciudad, WiFi, TV, AC
- **102**: $500/noche - Económica, WiFi, TV, AC
- **103**: $550/noche - Premium con balcón y minibar

### Habitaciones Doble
- **201**: $800/noche - Espaciosa con cama queen
- **202**: $850/noche - Lujo con vista panorámica y jacuzzi
- **203**: $800/noche - Estándar confortable
- **204**: $900/noche - Familiar con cama extra (3 personas)

### Suites
- **301**: $1,500/noche - Presidencial con sala de estar
- **302**: $1,800/noche - Ejecutiva con 2 habitaciones (4 personas)
- **303**: $2,000/noche - Lujo con vista al mar y butler

---

## 🔧 API Endpoints (para desarrolladores)

### Base URL: `http://localhost:8000/api`

### Autenticación
```
POST /auth/register
POST /auth/login
POST /auth/logout
```

### Habitaciones
```
GET  /habitaciones
POST /habitaciones/buscar
```

### Reservas
```
POST   /reservas
GET    /reservas/mis-reservas
GET    /reservas/{id}
DELETE /reservas/{id}
```

### Pagos
```
POST /pagos
GET  /pagos/reserva/{id}
```

### Documentación Interactiva
```
http://localhost:8000/docs
```

---

## 📊 Sistema de Métricas

### Ejecutar Simulación
```powershell
python simulacion_5_dias.py
```

### Archivos Generados
```
data/
├── metricas_historicas.csv      # Datos tabulares
├── snapshots_metricas.json      # Estados por día
└── reporte_final.json           # Reporte completo

frontend/static/
├── dashboard_metricas.png       # Dashboard principal
├── semaforos_estado.png         # Indicadores visuales
├── grafico_defectos.png         # Tendencia de defectos
├── grafico_cobertura.png        # Evolución de cobertura
├── grafico_severidad.png        # Distribución de defectos
└── reporte_completo.png         # Reporte estilo PDF
```

### 8 Indicadores Implementados

1. **Cobertura de Código**: % de código cubierto por pruebas
2. **Tasa de Éxito**: % de pruebas que pasan
3. **Densidad de Defectos**: Defectos por cada 1000 líneas
4. **Efectividad**: % de defectos detectados
5. **Severidad**: Distribución Críticos/Mayores/Menores
6. **Velocidad**: Defectos resueltos por día
7. **Eficiencia**: Optimización de tiempo de ejecución
8. **Índice de Calidad**: Métrica compuesta general

### Criterios de Salida
El sistema evalúa 5 criterios para determinar si está listo para producción:
- ✅ Cobertura ≥ 80%
- ✅ Tasa de éxito ≥ 85%
- ✅ 0 defectos críticos
- ✅ Densidad ≤ 5
- ✅ Tendencia estable/decreciente

**Estado**: "LISTO PARA LIBERAR" cuando ≥ 4 criterios cumplidos

---

## 🐛 Solución de Problemas

### Backend no inicia
```powershell
# Verificar que las dependencias estén instaladas
pip install -r requirements.txt

# Verificar que la base de datos exista
python backend\init_db.py
```

### Frontend muestra error CORS
```powershell
# NO abrir index.html directamente
# Usar servidor HTTP:
cd frontend
python -m http.server 8080
```

### No se ven los gráficos de métricas
```powershell
# Ejecutar la simulación primero
python simulacion_5_dias.py
```

### Error "Module not found"
```powershell
# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### Base de datos corrupta
```powershell
# Eliminar y recrear
Remove-Item data\hotel.db
python backend\init_db.py
```

---

## 📞 Información Adicional

### Estructura de la Base de Datos
```
usuarios
├── id (PK)
├── nombre
├── email (unique)
├── password_hash
├── telefono
├── fecha_registro
└── activo

habitaciones
├── id (PK)
├── numero (unique)
├── tipo (Simple/Doble/Suite)
├── precio_noche
├── capacidad
├── descripcion
├── amenidades
└── disponible

reservas
├── id (PK)
├── usuario_id (FK → usuarios)
├── habitacion_id (FK → habitaciones)
├── fecha_entrada
├── fecha_salida
├── fecha_reserva
├── num_huespedes
├── precio_total
├── estado
└── notas

pagos
├── id (PK)
├── reserva_id (FK → reservas, unique)
├── monto
├── metodo_pago
├── estado_pago
├── numero_transaccion
└── fecha_pago

logs_actividad
├── id (PK)
├── usuario_id (FK → usuarios)
├── reserva_id (FK → reservas)
├── accion
├── descripcion
├── ip_address
└── timestamp
```

### Tecnologías
- **Backend**: FastAPI 0.104.1, Python 3.8+
- **Base de Datos**: SQLite 3
- **ORM**: SQLAlchemy 2.0
- **Validación**: Pydantic 2.5
- **Autenticación**: Passlib + Bcrypt
- **Análisis**: Pandas 2.1, NumPy 1.26
- **Visualización**: Matplotlib 3.8
- **Frontend**: HTML5, CSS3, Vanilla JavaScript

---

## ✅ Checklist de Verificación

Antes de usar el sistema, verifica:

- [ ] Python 3.8+ instalado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Base de datos inicializada (`python backend\init_db.py`)
- [ ] Backend corriendo en puerto 8000
- [ ] Frontend corriendo en puerto 8080
- [ ] (Opcional) Simulación ejecutada para ver métricas

---

## 🎓 Casos de Uso Ejemplo

### Caso 1: Usuario nuevo busca habitación para fin de semana
1. Registrarse con email y contraseña
2. Buscar habitación Doble para 2 personas
3. Seleccionar viernes a domingo
4. Reservar habitación 201
5. Pagar con tarjeta
6. Confirmar reserva

### Caso 2: Usuario consulta sus reservas
1. Login con credenciales
2. Ir a "Mis Reservas"
3. Ver estado de todas las reservas
4. Cancelar una reserva pendiente si es necesario

### Caso 3: Administrador revisa métricas de calidad
1. Login con admin@test.com
2. Ir a "Métricas del Sistema"
3. Revisar dashboard completo
4. Analizar semáforos de estado
5. Verificar tendencias de defectos
6. Evaluar criterios de salida

---

## 💡 Tips Útiles

- Las fechas de entrada deben ser futuras
- La fecha de salida debe ser posterior a la entrada
- Los pagos tienen 90% de probabilidad de éxito (simulado)
- Solo se pueden cancelar reservas en estado "Pendiente"
- Los gráficos se actualizan al ejecutar la simulación
- Usa la API Docs (`/docs`) para probar endpoints directamente
- Los logs se registran automáticamente en la tabla `logs_actividad`

---

**¡Disfruta explorando el sistema! 🚀**
