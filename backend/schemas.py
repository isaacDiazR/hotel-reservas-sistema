"""
Esquemas Pydantic para validación de datos
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List


# Esquemas de Usuario
class UsuarioBase(BaseModel):
    nombre: str
    email: EmailStr
    telefono: Optional[str] = None


class UsuarioCreate(UsuarioBase):
    password: str


class UsuarioLogin(BaseModel):
    email: EmailStr
    password: str


class UsuarioResponse(UsuarioBase):
    id: int
    fecha_registro: datetime
    activo: bool
    
    class Config:
        from_attributes = True


# Esquemas de Habitación
class HabitacionBase(BaseModel):
    numero: str
    tipo: str  # Simple, Doble, Suite
    precio_noche: float
    capacidad: int
    descripcion: Optional[str] = None
    amenidades: Optional[str] = None


class HabitacionCreate(HabitacionBase):
    pass


class HabitacionResponse(HabitacionBase):
    id: int
    disponible: bool
    
    class Config:
        from_attributes = True


# Esquemas de Búsqueda
class BusquedaHabitaciones(BaseModel):
    tipo: Optional[str] = None  # Simple, Doble, Suite
    fecha_entrada: datetime
    fecha_salida: datetime
    num_huespedes: int = 1
    precio_max: Optional[float] = None


# Esquemas de Reserva
class ReservaBase(BaseModel):
    habitacion_id: int
    fecha_entrada: datetime
    fecha_salida: datetime
    num_huespedes: int


class ReservaCreate(ReservaBase):
    notas: Optional[str] = None


class ReservaResponse(ReservaBase):
    id: int
    usuario_id: int
    fecha_reserva: datetime
    precio_total: float
    estado: str
    notas: Optional[str] = None
    
    class Config:
        from_attributes = True


# Esquemas de Pago
class PagoBase(BaseModel):
    reserva_id: int
    monto: float
    metodo_pago: str  # Tarjeta, Efectivo, Transferencia


class PagoCreate(PagoBase):
    numero_tarjeta: Optional[str] = Field(None, min_length=16, max_length=16)


class PagoResponse(PagoBase):
    id: int
    estado_pago: str
    numero_transaccion: str
    fecha_pago: datetime
    
    class Config:
        from_attributes = True


# Esquema de Sesión
class SessionToken(BaseModel):
    access_token: str
    token_type: str = "bearer"
    usuario: UsuarioResponse


# Esquema de Disponibilidad
class DisponibilidadResponse(BaseModel):
    habitacion: HabitacionResponse
    disponible: bool
    precio_total: float
    noches: int
