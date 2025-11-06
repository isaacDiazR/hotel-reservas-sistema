"""
API Backend - Sistema de Reservas de Hotel
FastAPI con endpoints para búsqueda, reservas, autenticación y pagos
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import List, Optional
import secrets
import uvicorn

from database import get_db, init_db, Usuario, Habitacion, Reserva, Pago, LogActividad
from schemas import (
    UsuarioCreate, UsuarioLogin, UsuarioResponse, SessionToken,
    HabitacionResponse, BusquedaHabitaciones, DisponibilidadResponse,
    ReservaCreate, ReservaResponse, PagoCreate, PagoResponse
)

# Inicialización
app = FastAPI(
    title="Hotel Reservas API",
    description="Sistema de reservas de hotel con gestión completa",
    version="1.0.0"
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Seguridad
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)
security = HTTPBearer()

# Almacenamiento de sesiones (en producción usar Redis)
active_sessions = {}


# ============== UTILIDADES ==============

def hash_password(password: str) -> str:
    """Hash de contraseña"""
    # Truncar password si es muy largo (bcrypt tiene límite de 72 bytes)
    if len(password.encode('utf-8')) > 72:
        password = password[:72]
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verificar contraseña"""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token() -> str:
    """Crear token de acceso"""
    return secrets.token_urlsafe(32)


def log_actividad(db: Session, usuario_id: Optional[int], accion: str, descripcion: str, reserva_id: Optional[int] = None):
    """Registrar actividad en logs"""
    log = LogActividad(
        usuario_id=usuario_id,
        reserva_id=reserva_id,
        accion=accion,
        descripcion=descripcion,
        ip_address="127.0.0.1"
    )
    db.add(log)
    db.commit()


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)) -> Usuario:
    """Obtener usuario actual desde el token"""
    token = credentials.credentials
    if token not in active_sessions:
        raise HTTPException(status_code=401, detail="Sesión inválida o expirada")
    
    usuario_id = active_sessions[token]
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")
    
    return usuario


# ============== ENDPOINTS DE AUTENTICACIÓN ==============

@app.post("/api/auth/register", response_model=UsuarioResponse, status_code=201)
async def registrar_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    """Registrar nuevo usuario"""
    # Verificar si el email ya existe
    db_usuario = db.query(Usuario).filter(Usuario.email == usuario.email).first()
    if db_usuario:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    
    # Crear usuario
    nuevo_usuario = Usuario(
        nombre=usuario.nombre,
        email=usuario.email,
        telefono=usuario.telefono,
        password_hash=hash_password(usuario.password)
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    
    log_actividad(db, nuevo_usuario.id, "registro", f"Usuario registrado: {usuario.email}")
    
    return nuevo_usuario


@app.post("/api/auth/login", response_model=SessionToken)
async def login(credenciales: UsuarioLogin, db: Session = Depends(get_db)):
    """Iniciar sesión"""
    # Buscar usuario
    usuario = db.query(Usuario).filter(Usuario.email == credenciales.email).first()
    if not usuario or not verify_password(credenciales.password, usuario.password_hash):
        log_actividad(db, None, "login_fallido", f"Intento de login fallido: {credenciales.email}")
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    
    if not usuario.activo:
        raise HTTPException(status_code=403, detail="Usuario inactivo")
    
    # Crear token de sesión
    token = create_access_token()
    active_sessions[token] = usuario.id
    
    log_actividad(db, usuario.id, "login", f"Usuario inició sesión: {usuario.email}")
    
    return SessionToken(
        access_token=token,
        usuario=usuario
    )


@app.post("/api/auth/logout")
async def logout(current_user: Usuario = Depends(get_current_user), credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    """Cerrar sesión"""
    token = credentials.credentials
    if token in active_sessions:
        del active_sessions[token]
    
    log_actividad(db, current_user.id, "logout", f"Usuario cerró sesión: {current_user.email}")
    
    return {"message": "Sesión cerrada correctamente"}


# ============== ENDPOINTS DE HABITACIONES ==============

@app.get("/api/habitaciones", response_model=List[HabitacionResponse])
async def listar_habitaciones(
    tipo: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Listar todas las habitaciones disponibles"""
    query = db.query(Habitacion)
    
    if tipo:
        query = query.filter(Habitacion.tipo == tipo)
    
    habitaciones = query.all()
    return habitaciones


@app.post("/api/habitaciones/buscar", response_model=List[DisponibilidadResponse])
async def buscar_habitaciones(
    busqueda: BusquedaHabitaciones,
    db: Session = Depends(get_db)
):
    """Buscar habitaciones disponibles por tipo, fecha y precio"""
    # Validar fechas
    if busqueda.fecha_entrada >= busqueda.fecha_salida:
        raise HTTPException(status_code=400, detail="La fecha de entrada debe ser anterior a la salida")
    
    if busqueda.fecha_entrada < datetime.now():
        raise HTTPException(status_code=400, detail="La fecha de entrada no puede ser en el pasado")
    
    # Construir query
    query = db.query(Habitacion).filter(Habitacion.disponible == True)
    
    if busqueda.tipo:
        query = query.filter(Habitacion.tipo == busqueda.tipo)
    
    if busqueda.precio_max:
        query = query.filter(Habitacion.precio_noche <= busqueda.precio_max)
    
    query = query.filter(Habitacion.capacidad >= busqueda.num_huespedes)
    
    habitaciones = query.all()
    
    # Verificar disponibilidad por fechas
    resultados = []
    for habitacion in habitaciones:
        # Buscar reservas que se solapen
        reservas_solapadas = db.query(Reserva).filter(
            Reserva.habitacion_id == habitacion.id,
            Reserva.estado.in_(["Pendiente", "Confirmada"]),
            Reserva.fecha_entrada < busqueda.fecha_salida,
            Reserva.fecha_salida > busqueda.fecha_entrada
        ).count()
        
        disponible = reservas_solapadas == 0
        noches = (busqueda.fecha_salida - busqueda.fecha_entrada).days
        precio_total = habitacion.precio_noche * noches
        
        resultados.append(DisponibilidadResponse(
            habitacion=habitacion,
            disponible=disponible,
            precio_total=precio_total,
            noches=noches
        ))
    
    return resultados


# ============== ENDPOINTS DE RESERVAS ==============

@app.post("/api/reservas", response_model=ReservaResponse, status_code=201)
async def crear_reserva(
    reserva: ReservaCreate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Crear nueva reserva con validación de disponibilidad"""
    # Validar fechas
    if reserva.fecha_entrada >= reserva.fecha_salida:
        raise HTTPException(status_code=400, detail="La fecha de entrada debe ser anterior a la salida")
    
    # Verificar que la habitación existe
    habitacion = db.query(Habitacion).filter(Habitacion.id == reserva.habitacion_id).first()
    if not habitacion:
        raise HTTPException(status_code=404, detail="Habitación no encontrada")
    
    # Verificar capacidad
    if reserva.num_huespedes > habitacion.capacidad:
        raise HTTPException(status_code=400, detail=f"La habitación solo tiene capacidad para {habitacion.capacidad} huéspedes")
    
    # Verificar disponibilidad
    reservas_solapadas = db.query(Reserva).filter(
        Reserva.habitacion_id == reserva.habitacion_id,
        Reserva.estado.in_(["Pendiente", "Confirmada"]),
        Reserva.fecha_entrada < reserva.fecha_salida,
        Reserva.fecha_salida > reserva.fecha_entrada
    ).count()
    
    if reservas_solapadas > 0:
        raise HTTPException(status_code=409, detail="La habitación no está disponible en las fechas seleccionadas")
    
    # Calcular precio
    noches = (reserva.fecha_salida - reserva.fecha_entrada).days
    precio_total = habitacion.precio_noche * noches
    
    # Crear reserva
    nueva_reserva = Reserva(
        usuario_id=current_user.id,
        habitacion_id=reserva.habitacion_id,
        fecha_entrada=reserva.fecha_entrada,
        fecha_salida=reserva.fecha_salida,
        num_huespedes=reserva.num_huespedes,
        precio_total=precio_total,
        estado="Pendiente",
        notas=reserva.notas
    )
    db.add(nueva_reserva)
    db.commit()
    db.refresh(nueva_reserva)
    
    log_actividad(db, current_user.id, "crear_reserva", f"Reserva creada para habitación {habitacion.numero}", nueva_reserva.id)
    
    return nueva_reserva


@app.get("/api/reservas/mis-reservas", response_model=List[ReservaResponse])
async def obtener_mis_reservas(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Obtener todas las reservas del usuario actual"""
    reservas = db.query(Reserva).filter(Reserva.usuario_id == current_user.id).order_by(Reserva.fecha_reserva.desc()).all()
    return reservas


@app.get("/api/reservas/{reserva_id}", response_model=ReservaResponse)
async def obtener_reserva(
    reserva_id: int,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Obtener detalles de una reserva específica"""
    reserva = db.query(Reserva).filter(
        Reserva.id == reserva_id,
        Reserva.usuario_id == current_user.id
    ).first()
    
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    return reserva


@app.delete("/api/reservas/{reserva_id}")
async def cancelar_reserva(
    reserva_id: int,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cancelar una reserva"""
    reserva = db.query(Reserva).filter(
        Reserva.id == reserva_id,
        Reserva.usuario_id == current_user.id
    ).first()
    
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    if reserva.estado == "Completada":
        raise HTTPException(status_code=400, detail="No se puede cancelar una reserva completada")
    
    reserva.estado = "Cancelada"
    db.commit()
    
    log_actividad(db, current_user.id, "cancelar_reserva", f"Reserva cancelada: {reserva_id}", reserva_id)
    
    return {"message": "Reserva cancelada correctamente"}


# ============== ENDPOINTS DE PAGOS (SIMULADOS) ==============

@app.post("/api/pagos", response_model=PagoResponse, status_code=201)
async def procesar_pago(
    pago_data: PagoCreate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Procesar pago simulado para una reserva"""
    # Verificar que la reserva existe y pertenece al usuario
    reserva = db.query(Reserva).filter(
        Reserva.id == pago_data.reserva_id,
        Reserva.usuario_id == current_user.id
    ).first()
    
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    if reserva.estado != "Pendiente":
        raise HTTPException(status_code=400, detail="La reserva no está en estado pendiente")
    
    # Verificar que no exista ya un pago
    pago_existente = db.query(Pago).filter(Pago.reserva_id == pago_data.reserva_id).first()
    if pago_existente:
        raise HTTPException(status_code=400, detail="Ya existe un pago para esta reserva")
    
    # Validar monto
    if pago_data.monto != reserva.precio_total:
        raise HTTPException(status_code=400, detail="El monto no coincide con el precio de la reserva")
    
    # SIMULACIÓN DE PAGO: 90% de éxito
    import random
    pago_exitoso = random.random() < 0.9
    
    estado_pago = "Aprobado" if pago_exitoso else "Rechazado"
    numero_transaccion = f"TRX-{secrets.token_hex(8).upper()}" if pago_exitoso else None
    
    # Crear registro de pago
    nuevo_pago = Pago(
        reserva_id=pago_data.reserva_id,
        monto=pago_data.monto,
        metodo_pago=pago_data.metodo_pago,
        estado_pago=estado_pago,
        numero_transaccion=numero_transaccion
    )
    db.add(nuevo_pago)
    
    # Actualizar estado de reserva si el pago fue exitoso
    if pago_exitoso:
        reserva.estado = "Confirmada"
    
    db.commit()
    db.refresh(nuevo_pago)
    
    log_actividad(db, current_user.id, "procesar_pago", f"Pago {estado_pago} - Reserva {reserva.id}", reserva.id)
    
    return nuevo_pago


@app.get("/api/pagos/reserva/{reserva_id}", response_model=PagoResponse)
async def obtener_pago_reserva(
    reserva_id: int,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Obtener información del pago de una reserva"""
    # Verificar que la reserva pertenece al usuario
    reserva = db.query(Reserva).filter(
        Reserva.id == reserva_id,
        Reserva.usuario_id == current_user.id
    ).first()
    
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    pago = db.query(Pago).filter(Pago.reserva_id == reserva_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="No se encontró pago para esta reserva")
    
    return pago


# ============== ENDPOINT DE ESTADÍSTICAS ==============

@app.get("/api/stats")
async def obtener_estadisticas(db: Session = Depends(get_db)):
    """Obtener estadísticas generales del sistema"""
    total_usuarios = db.query(Usuario).count()
    total_habitaciones = db.query(Habitacion).count()
    total_reservas = db.query(Reserva).count()
    reservas_activas = db.query(Reserva).filter(Reserva.estado.in_(["Pendiente", "Confirmada"])).count()
    pagos_aprobados = db.query(Pago).filter(Pago.estado_pago == "Aprobado").count()
    
    return {
        "total_usuarios": total_usuarios,
        "total_habitaciones": total_habitaciones,
        "total_reservas": total_reservas,
        "reservas_activas": reservas_activas,
        "pagos_aprobados": pagos_aprobados
    }


# ============== EVENTO DE INICIO ==============

@app.on_event("startup")
async def startup_event():
    """Inicializar la base de datos al iniciar"""
    init_db()
    print("✓ API iniciada correctamente")


# ============== ENDPOINT RAÍZ ==============

@app.get("/")
async def root():
    return {
        "message": "API de Reservas de Hotel",
        "version": "1.0.0",
        "docs": "/docs"
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
