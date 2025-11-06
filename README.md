# 🏨 Sistema de Reservas de Hotel

Sistema completo de gestión de reservas de hotel con backend en FastAPI, frontend web, y sistema de métricas de testing.

## 📋 Características Principales

### Backend (FastAPI)
- ✅ API RESTful completa
- ✅ Autenticación con tokens (Login/Register)
- ✅ Sistema de sesiones básico
- ✅ Búsqueda de habitaciones por tipo (Simple, Doble, Suite)
- ✅ Validación de disponibilidad por fechas
- ✅ Gestión completa de reservas
- ✅ Simulador de pagos (90% de éxito)

### Base de Datos (SQLite)
- ✅ 5 tablas relacionadas:
  1. **usuarios** - Gestión de usuarios
  2. **habitaciones** - Catálogo de habitaciones
  3. **reservas** - Registro de reservas
  4. **pagos** - Transacciones de pago
  5. **logs_actividad** - Auditoría del sistema

### Sistema de Métricas (sistema_metricas.py)
- ✅ Clase `MetricasTesting` con 8 indicadores:
  1. **Cobertura de Código** - Porcentaje de código cubierto
  2. **Tasa de Éxito** - Pruebas exitosas vs totales
  3. **Densidad de Defectos** - Defectos por KLOC
  4. **Efectividad de Pruebas** - Capacidad de detectar defectos
  5. **Distribución por Severidad** - Clasificación de defectos
  6. **Velocidad de Resolución** - Defectos resueltos por día
  7. **Eficiencia de Tiempo** - Optimización de ejecución
  8. **Índice de Calidad** - Métrica compuesta

- ✅ Funciones principales:
  - `calcular_cobertura()` - Calcula cobertura de código
  - `detectar_tendencias()` - Análisis de regresión lineal
  - `criterios_salida()` - Evalúa si está listo para producción
  
- ✅ Uso de **pandas** para manejo de datos históricos

### Dashboard Web (Matplotlib)
- ✅ Gráficos de tendencias exportados como PNG
- ✅ Semáforos de estado (VERDE/AMARILLO/ROJO)
- ✅ Visualizaciones:
  - Dashboard completo
  - Gráfico de defectos
  - Gráfico de cobertura
  - Distribución por severidad
  - Reporte completo estilo PDF

### Simulación de 5 Días
- ✅ Dataset sintético de descubrimiento de defectos
- ✅ Actualización diaria de métricas
- ✅ Generación de snapshots por día
- ✅ Exportación de datos (CSV + JSON)
- ✅ Generación automática de gráficos

## 🚀 Instalación y Ejecución

### 1. Requisitos Previos
```powershell
# Verificar Python 3.8+
python --version
```

### 2. Instalar Dependencias
```powershell
cd hotel_reservas
pip install -r requirements.txt
```

### 3. Inicializar Base de Datos
```powershell
python backend/init_db.py
```

**Usuarios de Prueba Creados:**
- Email: `admin@test.com` / Password: `admin123`
- Email: `juan@test.com` / Password: `juan123`

**Habitaciones Creadas:**
- 3 habitaciones Simple ($500-$550/noche)
- 4 habitaciones Doble ($800-$900/noche)
- 3 Suites ($1500-$2000/noche)

### 4. Ejecutar Simulación de Métricas (Opcional)
```powershell
python simulacion_5_dias.py
```

Esto generará:
- `data/metricas_historicas.csv` - Datos históricos
- `data/snapshots_metricas.json` - Snapshots diarios
- `data/reporte_final.json` - Reporte completo
- `frontend/static/*.png` - Todos los gráficos

### 5. Iniciar el Servidor Backend
```powershell
cd backend
python main.py
```

El servidor estará disponible en: `http://localhost:8000`

API Docs: `http://localhost:8000/docs`

### 6. Abrir el Frontend
```powershell
cd frontend
# Opción 1: Abrir directamente index.html en el navegador
start index.html

# Opción 2: Usar un servidor HTTP simple (recomendado)
python -m http.server 8080
# Luego abrir: http://localhost:8080
```

## 📁 Estructura del Proyecto

```
hotel_reservas/
├── backend/
│   ├── main.py              # API FastAPI principal
│   ├── database.py          # Modelos SQLAlchemy (5 tablas)
│   ├── schemas.py           # Esquemas Pydantic
│   └── init_db.py           # Script de inicialización
├── frontend/
│   ├── index.html           # Interfaz web completa
│   └── static/              # Gráficos generados
├── metrics/
│   ├── sistema_metricas.py  # Clase MetricasTesting (8 indicadores)
│   └── dashboard.py         # Generador de gráficos
├── data/
│   ├── hotel.db             # Base de datos SQLite
│   ├── metricas_historicas.csv
│   ├── snapshots_metricas.json
│   └── reporte_final.json
├── simulacion_5_dias.py     # Simulador de testing
├── requirements.txt         # Dependencias Python
└── README.md               # Este archivo
```

## 🎯 Funcionalidades del Sistema

### Para Usuarios
1. **Registro e Inicio de Sesión**
   - Crear cuenta nueva
   - Autenticación segura con bcrypt
   - Gestión de sesiones con tokens

2. **Búsqueda de Habitaciones**
   - Filtrar por tipo (Simple/Doble/Suite)
   - Seleccionar fechas de entrada/salida
   - Número de huéspedes
   - Ver disponibilidad en tiempo real

3. **Reservas**
   - Crear reservas con validación de disponibilidad
   - Ver todas mis reservas
   - Cancelar reservas pendientes
   - Estados: Pendiente, Confirmada, Cancelada, Completada

4. **Pagos Simulados**
   - Procesar pagos después de reservar
   - Simulación: 90% de éxito
   - Métodos: Tarjeta, Efectivo, Transferencia
   - Número de transacción generado

5. **Dashboard de Métricas**
   - Visualizar gráficos de testing
   - Semáforos de estado
   - Tendencias de calidad

## 📊 Sistema de Métricas Detallado

### 8 Indicadores Implementados

#### 1. Cobertura de Código
```python
Fórmula: (Líneas Ejecutadas / Líneas Totales) * 100
Umbral: ≥ 80% (Verde), ≥ 60% (Amarillo), < 60% (Rojo)
```

#### 2. Tasa de Éxito
```python
Fórmula: (Pruebas Exitosas / Pruebas Totales) * 100
Umbral: ≥ 85% (Verde), ≥ 70% (Amarillo), < 70% (Rojo)
```

#### 3. Densidad de Defectos
```python
Fórmula: Defectos Encontrados / KLOC
Umbral: ≤ 5 (Verde), ≤ 10 (Amarillo), > 10 (Rojo)
```

#### 4. Efectividad de Pruebas
```python
Fórmula: (Defectos Encontrados / Defectos Totales) * 100
Umbral: ≥ 75% (Verde), ≥ 60% (Amarillo), < 60% (Rojo)
```

#### 5. Distribución por Severidad
- Críticos (bloquean funcionalidad)
- Mayores (impacto significativo)
- Menores (impacto menor)
- Estado: VERDE si 0 críticos, AMARILLO si ≤ 2, ROJO si > 2

#### 6. Velocidad de Resolución
```python
Fórmula: Defectos Resueltos / Días
Umbral: ≥ 3.0 (Verde), ≥ 1.5 (Amarillo), < 1.5 (Rojo)
```

#### 7. Eficiencia de Tiempo
```python
Fórmula: (1 - (Tiempo Actual - Baseline) / Baseline) * 100
Umbral: ≥ 90% (Verde), ≥ 75% (Amarillo), < 75% (Rojo)
```

#### 8. Índice de Calidad
```python
Fórmula: (Cobertura * 0.3 + Tasa Éxito * 0.5 + Densidad Normalizada * 0.2)
Umbral: ≥ 85% (Excelente), ≥ 70% (Aceptable), < 70% (Requiere Atención)
```

### Funciones Clave

#### `calcular_cobertura(lineas_ejecutadas, lineas_totales)`
Calcula el porcentaje de cobertura de código y determina el estado según umbrales.

#### `detectar_tendencias(metrica, ventana=3)`
Usa regresión lineal para detectar si una métrica está:
- CRECIENTE ↗
- DECRECIENTE ↘
- ESTABLE →

#### `criterios_salida()`
Evalúa 5 criterios para determinar si el software está listo para producción:
1. Cobertura ≥ 80%
2. Tasa de éxito ≥ 85%
3. Defectos críticos = 0
4. Densidad de defectos ≤ 5
5. Tendencia de defectos estable o decreciente

## 🔧 Endpoints de la API

### Autenticación
- `POST /api/auth/register` - Registrar usuario
- `POST /api/auth/login` - Iniciar sesión
- `POST /api/auth/logout` - Cerrar sesión

### Habitaciones
- `GET /api/habitaciones` - Listar todas
- `POST /api/habitaciones/buscar` - Buscar con filtros

### Reservas
- `POST /api/reservas` - Crear reserva
- `GET /api/reservas/mis-reservas` - Listar mis reservas
- `GET /api/reservas/{id}` - Detalles de reserva
- `DELETE /api/reservas/{id}` - Cancelar reserva

### Pagos
- `POST /api/pagos` - Procesar pago
- `GET /api/pagos/reserva/{id}` - Obtener pago de reserva

### Estadísticas
- `GET /api/stats` - Estadísticas generales

## 📈 Interpretación de Métricas

### Semáforos de Estado
- 🟢 **VERDE**: Cumple o supera los estándares de calidad
- 🟡 **AMARILLO**: Aceptable pero requiere monitoreo
- 🔴 **ROJO**: Requiere atención inmediata

### Criterios de Salida
El sistema está listo para producción cuando:
- Al menos 4 de 5 criterios están cumplidos
- Estado: "LISTO PARA LIBERAR"
- Defectos críticos = 0

## 🛠️ Tecnologías Utilizadas

- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Base de Datos**: SQLite
- **Seguridad**: Passlib + Bcrypt
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Análisis**: Pandas, NumPy
- **Visualización**: Matplotlib
- **Testing**: Sistema de métricas personalizado

## 📝 Notas Importantes

1. **Base de Datos**: Se crea automáticamente en `data/hotel.db`
2. **Pagos Simulados**: No se procesa dinero real (90% de éxito simulado)
3. **Métricas**: Ejecutar `simulacion_5_dias.py` para generar gráficos
4. **CORS**: Configurado para permitir todas las origins (desarrollo)
5. **Tokens**: Se almacenan en memoria (no persistentes)

## 🐛 Troubleshooting

### Error: "Module not found"
```powershell
pip install -r requirements.txt
```

### Error: "Database not found"
```powershell
python backend/init_db.py
```

### Error: "CORS policy"
- Asegúrate de que el backend esté corriendo en puerto 8000
- Usa un servidor HTTP para el frontend, no abras index.html directamente

### No se ven los gráficos de métricas
```powershell
python simulacion_5_dias.py
```

## 📄 Licencia

Este proyecto es para fines educativos y demostración de conceptos de Ingeniería de Software.

## 👥 Autor

Desarrollado como sistema integral de reservas con métricas de testing basadas en IEEE 829.

---

**¡Listo para usar! 🚀**

Para iniciar rápidamente:
```powershell
pip install -r requirements.txt
python backend/init_db.py
python simulacion_5_dias.py
python backend/main.py
# En otra terminal:
cd frontend && python -m http.server 8080
```

Luego abre: `http://localhost:8080` y usa `admin@test.com` / `admin123`
