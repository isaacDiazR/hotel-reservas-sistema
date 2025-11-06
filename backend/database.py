"""
Sistema de Base de Datos - Hotel Reservas
5 tablas relacionadas: usuarios, habitaciones, reservas, pagos, logs_actividad
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

# Configuración de la base de datos
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'hotel.db')
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# TABLA 1: Usuarios
class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    telefono = Column(String(20))
    fecha_registro = Column(DateTime, default=datetime.now)
    activo = Column(Boolean, default=True)
    
    # Relaciones
    reservas = relationship("Reserva", back_populates="usuario")
    logs = relationship("LogActividad", back_populates="usuario")


# TABLA 2: Habitaciones
class Habitacion(Base):
    __tablename__ = "habitaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(10), unique=True, nullable=False)
    tipo = Column(String(20), nullable=False)  # Simple, Doble, Suite
    precio_noche = Column(Float, nullable=False)
    capacidad = Column(Integer, nullable=False)
    descripcion = Column(Text)
    amenidades = Column(String(255))  # WiFi, TV, Minibar, etc.
    disponible = Column(Boolean, default=True)
    
    # Relaciones
    reservas = relationship("Reserva", back_populates="habitacion")


# TABLA 3: Reservas
class Reserva(Base):
    __tablename__ = "reservas"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    habitacion_id = Column(Integer, ForeignKey("habitaciones.id"), nullable=False)
    fecha_entrada = Column(DateTime, nullable=False)
    fecha_salida = Column(DateTime, nullable=False)
    fecha_reserva = Column(DateTime, default=datetime.now)
    num_huespedes = Column(Integer, nullable=False)
    precio_total = Column(Float, nullable=False)
    estado = Column(String(20), default="Pendiente")  # Pendiente, Confirmada, Cancelada, Completada
    notas = Column(Text)
    
    # Relaciones
    usuario = relationship("Usuario", back_populates="reservas")
    habitacion = relationship("Habitacion", back_populates="reservas")
    pago = relationship("Pago", back_populates="reserva", uselist=False)
    logs = relationship("LogActividad", back_populates="reserva")


# TABLA 4: Pagos (Simulados)
class Pago(Base):
    __tablename__ = "pagos"
    
    id = Column(Integer, primary_key=True, index=True)
    reserva_id = Column(Integer, ForeignKey("reservas.id"), nullable=False, unique=True)
    monto = Column(Float, nullable=False)
    metodo_pago = Column(String(50))  # Tarjeta, Efectivo, Transferencia
    estado_pago = Column(String(20), default="Pendiente")  # Pendiente, Aprobado, Rechazado
    numero_transaccion = Column(String(100))
    fecha_pago = Column(DateTime, default=datetime.now)
    
    # Relaciones
    reserva = relationship("Reserva", back_populates="pago")


# TABLA 5: Logs de Actividad
class LogActividad(Base):
    __tablename__ = "logs_actividad"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    reserva_id = Column(Integer, ForeignKey("reservas.id"))
    accion = Column(String(100), nullable=False)  # login, búsqueda, reserva, pago, etc.
    descripcion = Column(Text)
    ip_address = Column(String(45))
    timestamp = Column(DateTime, default=datetime.now)
    
    # Relaciones
    usuario = relationship("Usuario", back_populates="logs")
    reserva = relationship("Reserva", back_populates="logs")


# Función para crear todas las tablas
def init_db():
    """Inicializa la base de datos creando todas las tablas"""
    Base.metadata.create_all(bind=engine)
    print("✓ Base de datos inicializada correctamente")


# Función para obtener sesión de base de datos
def get_db():
    """Generador de sesiones de base de datos"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
