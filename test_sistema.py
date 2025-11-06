"""
Script de prueba para verificar el funcionamiento del sistema
Ejecuta pruebas básicas de los módulos principales
"""

def test_imports():
    """Verificar que todos los módulos se pueden importar"""
    print("=" * 60)
    print("TEST 1: Verificando imports de módulos")
    print("=" * 60)
    
    try:
        print("  → Importando backend.database...")
        from backend.database import init_db, Usuario, Habitacion, Reserva, Pago, LogActividad
        print("    ✓ database.py OK")
        
        print("  → Importando backend.schemas...")
        from backend.schemas import UsuarioCreate, HabitacionResponse
        print("    ✓ schemas.py OK")
        
        print("  → Importando metrics.sistema_metricas...")
        from metrics.sistema_metricas import MetricasTesting
        print("    ✓ sistema_metricas.py OK")
        
        print("  → Importando metrics.dashboard...")
        from metrics.dashboard import DashboardMetricas
        print("    ✓ dashboard.py OK")
        
        print("\n✓ Todos los imports exitosos\n")
        return True
    except Exception as e:
        print(f"\n✗ Error en imports: {e}\n")
        return False


def test_metricas():
    """Probar el sistema de métricas"""
    print("=" * 60)
    print("TEST 2: Sistema de Métricas")
    print("=" * 60)
    
    try:
        from metrics.sistema_metricas import MetricasTesting
        
        # Crear instancia
        metricas = MetricasTesting("Test Hotel")
        print("  ✓ MetricasTesting instanciado")
        
        # Probar indicadores
        print("\n  Probando 8 indicadores:")
        
        # 1. Cobertura
        cobertura = metricas.calcular_cobertura(800, 1000)
        print(f"    1. Cobertura: {cobertura['cobertura_porcentaje']}% - {cobertura['estado']}")
        
        # 2. Tasa de éxito
        tasa = metricas.calcular_tasa_exito(85, 100)
        print(f"    2. Tasa Éxito: {tasa['tasa_exito']}% - {tasa['estado']}")
        
        # 3. Densidad
        densidad = metricas.calcular_densidad_defectos(5, 1.0)
        print(f"    3. Densidad: {densidad['densidad']} - {densidad['estado']}")
        
        # 4. Efectividad
        efectividad = metricas.calcular_efectividad_pruebas(40, 50)
        print(f"    4. Efectividad: {efectividad['efectividad']}% - {efectividad['estado']}")
        
        # 5. Severidad
        severidad = metricas.calcular_distribucion_severidad(1, 5, 10)
        print(f"    5. Severidad: C:{severidad['criticos']} M:{severidad['mayores']} m:{severidad['menores']} - {severidad['estado']}")
        
        # 6. Velocidad
        velocidad = metricas.calcular_velocidad_resolucion(10, 3)
        print(f"    6. Velocidad: {velocidad['velocidad']} def/día - {velocidad['estado']}")
        
        # 7. Eficiencia
        eficiencia = metricas.calcular_eficiencia_tiempo(42.0, 45.0)
        print(f"    7. Eficiencia: {eficiencia['eficiencia']}% - {eficiencia['estado']}")
        
        # 8. Índice de calidad
        indice = metricas.calcular_indice_calidad(80.0, 85.0, 5.0)
        print(f"    8. Índice Calidad: {indice['indice_calidad']}% ({indice['nivel']}) - {indice['estado']}")
        
        # Agregar datos de prueba
        print("\n  Agregando datos de prueba...")
        metricas.agregar_datos_dia(1, {
            'pruebas_ejecutadas': 50,
            'pruebas_exitosas': 42,
            'pruebas_fallidas': 8,
            'defectos_encontrados': 15,
            'defectos_criticos': 2,
            'defectos_mayores': 7,
            'defectos_menores': 6,
            'tiempo_ejecucion': 45.5,
            'cobertura_codigo': 75.0
        })
        print("    ✓ Día 1 agregado")
        
        metricas.agregar_datos_dia(2, {
            'pruebas_ejecutadas': 60,
            'pruebas_exitosas': 52,
            'pruebas_fallidas': 8,
            'defectos_encontrados': 12,
            'defectos_criticos': 1,
            'defectos_mayores': 6,
            'defectos_menores': 5,
            'tiempo_ejecucion': 43.2,
            'cobertura_codigo': 80.0
        })
        print("    ✓ Día 2 agregado")
        
        # Detectar tendencias
        print("\n  Detectando tendencias...")
        tendencia = metricas.detectar_tendencias('defectos_encontrados')
        print(f"    Tendencia defectos: {tendencia['tendencia']} {tendencia['direccion']}")
        
        print("\n✓ Sistema de métricas funcional\n")
        return True
        
    except Exception as e:
        print(f"\n✗ Error en métricas: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_database():
    """Probar la base de datos"""
    print("=" * 60)
    print("TEST 3: Base de Datos")
    print("=" * 60)
    
    try:
        from backend.database import init_db, SessionLocal, Usuario, Habitacion
        from backend.main import hash_password
        
        print("  → Inicializando base de datos...")
        init_db()
        print("    ✓ Base de datos inicializada")
        
        db = SessionLocal()
        
        # Verificar tablas
        print("\n  Verificando tablas:")
        usuarios_count = db.query(Usuario).count()
        habitaciones_count = db.query(Habitacion).count()
        
        print(f"    - Usuarios: {usuarios_count}")
        print(f"    - Habitaciones: {habitaciones_count}")
        
        db.close()
        
        print("\n✓ Base de datos funcional\n")
        return True
        
    except Exception as e:
        print(f"\n✗ Error en base de datos: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_schemas():
    """Probar los esquemas Pydantic"""
    print("=" * 60)
    print("TEST 4: Esquemas Pydantic")
    print("=" * 60)
    
    try:
        from backend.schemas import UsuarioCreate, HabitacionResponse, BusquedaHabitaciones
        from datetime import datetime, timedelta
        
        # Crear usuario
        usuario = UsuarioCreate(
            nombre="Test User",
            email="test@example.com",
            password="test123",
            telefono="+52 123 456 7890"
        )
        print(f"  ✓ UsuarioCreate: {usuario.email}")
        
        # Crear búsqueda
        busqueda = BusquedaHabitaciones(
            tipo="Doble",
            fecha_entrada=datetime.now() + timedelta(days=1),
            fecha_salida=datetime.now() + timedelta(days=3),
            num_huespedes=2
        )
        print(f"  ✓ BusquedaHabitaciones: {busqueda.tipo}, {busqueda.num_huespedes} huéspedes")
        
        print("\n✓ Esquemas funcionales\n")
        return True
        
    except Exception as e:
        print(f"\n✗ Error en esquemas: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Ejecutar todos los tests"""
    print("\n" + "=" * 60)
    print(" SISTEMA DE PRUEBAS - HOTEL RESERVAS")
    print("=" * 60 + "\n")
    
    resultados = []
    
    # Test 1: Imports
    resultados.append(("Imports", test_imports()))
    
    # Test 2: Métricas
    resultados.append(("Métricas", test_metricas()))
    
    # Test 3: Base de datos
    resultados.append(("Base de Datos", test_database()))
    
    # Test 4: Esquemas
    resultados.append(("Esquemas", test_schemas()))
    
    # Resumen
    print("=" * 60)
    print(" RESUMEN DE PRUEBAS")
    print("=" * 60)
    
    exitosos = sum(1 for _, resultado in resultados if resultado)
    total = len(resultados)
    
    for nombre, resultado in resultados:
        estado = "✓ PASS" if resultado else "✗ FAIL"
        print(f"  {nombre:20} {estado}")
    
    print(f"\nTotal: {exitosos}/{total} pruebas exitosas")
    
    if exitosos == total:
        print("\n🎉 ¡Todos los tests pasaron! El sistema está listo para usar.\n")
        return 0
    else:
        print(f"\n⚠️  {total - exitosos} test(s) fallaron. Revisa los errores arriba.\n")
        return 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
