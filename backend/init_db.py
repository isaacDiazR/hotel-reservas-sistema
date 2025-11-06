"""
Script para inicializar la base de datos con datos de prueba
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from backend.database import init_db, SessionLocal, Usuario, Habitacion
from backend.main import hash_password


def poblar_base_datos():
    """
    Poblar la base de datos con datos de ejemplo
    """
    print("Inicializando base de datos...")
    init_db()
    
    db = SessionLocal()
    
    try:
        # Verificar si ya hay datos
        if db.query(Usuario).count() > 0:
            print("⚠ La base de datos ya contiene datos")
            respuesta = input("¿Deseas borrar y recrear? (s/n): ")
            if respuesta.lower() != 's':
                print("Operación cancelada")
                return
            
            # Limpiar tablas
            db.query(Usuario).delete()
            db.query(Habitacion).delete()
            db.commit()
        
        print("\n📝 Creando usuarios de prueba...")
        
        # Usuario de prueba 1
        usuario1 = Usuario(
            nombre="Admin Test",
            email="admin@test.com",
            telefono="+52 123 456 7890",
            password_hash=hash_password("admin123")
        )
        db.add(usuario1)
        
        # Usuario de prueba 2
        usuario2 = Usuario(
            nombre="Juan Pérez",
            email="juan@test.com",
            telefono="+52 987 654 3210",
            password_hash=hash_password("juan123")
        )
        db.add(usuario2)
        
        print("✓ Usuarios creados")
        print("  - admin@test.com / admin123")
        print("  - juan@test.com / juan123")
        
        print("\n🏨 Creando habitaciones...")
        
        # Habitaciones Simples
        habitaciones_simples = [
            Habitacion(
                numero="101",
                tipo="Simple",
                precio_noche=500.0,
                capacidad=1,
                descripcion="Habitación simple confortable con vista a la ciudad",
                amenidades="WiFi, TV, Aire Acondicionado, Escritorio",
                disponible=True
            ),
            Habitacion(
                numero="102",
                tipo="Simple",
                precio_noche=500.0,
                capacidad=1,
                descripcion="Habitación simple económica",
                amenidades="WiFi, TV, Aire Acondicionado",
                disponible=True
            ),
            Habitacion(
                numero="103",
                tipo="Simple",
                precio_noche=550.0,
                capacidad=1,
                descripcion="Habitación simple premium con balcón",
                amenidades="WiFi, TV, Aire Acondicionado, Balcón, Minibar",
                disponible=True
            ),
        ]
        
        # Habitaciones Dobles
        habitaciones_dobles = [
            Habitacion(
                numero="201",
                tipo="Doble",
                precio_noche=800.0,
                capacidad=2,
                descripcion="Habitación doble espaciosa con cama queen",
                amenidades="WiFi, TV, Aire Acondicionado, Minibar, Caja Fuerte",
                disponible=True
            ),
            Habitacion(
                numero="202",
                tipo="Doble",
                precio_noche=850.0,
                capacidad=2,
                descripcion="Habitación doble de lujo con vista panorámica",
                amenidades="WiFi, TV, Aire Acondicionado, Balcón, Minibar, Jacuzzi",
                disponible=True
            ),
            Habitacion(
                numero="203",
                tipo="Doble",
                precio_noche=800.0,
                capacidad=2,
                descripcion="Habitación doble estándar",
                amenidades="WiFi, TV, Aire Acondicionado, Minibar",
                disponible=True
            ),
            Habitacion(
                numero="204",
                tipo="Doble",
                precio_noche=900.0,
                capacidad=3,
                descripcion="Habitación doble familiar con cama extra",
                amenidades="WiFi, TV, Aire Acondicionado, Minibar, Sofá Cama",
                disponible=True
            ),
        ]
        
        # Suites
        habitaciones_suites = [
            Habitacion(
                numero="301",
                tipo="Suite",
                precio_noche=1500.0,
                capacidad=2,
                descripcion="Suite presidencial con sala de estar",
                amenidades="WiFi, TV 4K, Aire Acondicionado, Balcón Privado, Minibar, Jacuzzi, Sala de Estar",
                disponible=True
            ),
            Habitacion(
                numero="302",
                tipo="Suite",
                precio_noche=1800.0,
                capacidad=4,
                descripcion="Suite ejecutiva con dos habitaciones",
                amenidades="WiFi, TV 4K, Aire Acondicionado, Balcón, Minibar, Jacuzzi, 2 Habitaciones, Sala",
                disponible=True
            ),
            Habitacion(
                numero="303",
                tipo="Suite",
                precio_noche=2000.0,
                capacidad=4,
                descripcion="Suite de lujo con vista al mar",
                amenidades="WiFi, TV 4K, Aire Acondicionado, Terraza Privada, Bar Privado, Jacuzzi, Butler",
                disponible=True
            ),
        ]
        
        # Agregar todas las habitaciones
        for hab in habitaciones_simples + habitaciones_dobles + habitaciones_suites:
            db.add(hab)
        
        db.commit()
        
        print("✓ Habitaciones creadas:")
        print(f"  - 3 habitaciones Simples ($500-$550/noche)")
        print(f"  - 4 habitaciones Dobles ($800-$900/noche)")
        print(f"  - 3 Suites ($1500-$2000/noche)")
        
        print(f"\n{'='*60}")
        print("✓ BASE DE DATOS INICIALIZADA CORRECTAMENTE")
        print(f"{'='*60}")
        print("\nYa puedes iniciar el servidor con: python backend/main.py")
        
    except Exception as e:
        print(f"\n❌ Error al poblar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    poblar_base_datos()
