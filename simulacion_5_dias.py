"""
Simulador de 5 Días de Ejecución de Pruebas
Dataset de defectos, actualización diaria y generación de snapshots
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from metrics.sistema_metricas import MetricasTesting
from metrics.dashboard import DashboardMetricas
import random
import json
import numpy as np
from datetime import datetime


def generar_dataset_dia(dia: int) -> dict:
    """
    Genera un dataset simulado para un día específico
    Simula descubrimiento progresivo de defectos
    """
    
    # Configuración base que evoluciona por día
    datasets = {
        1: {  # Día 1: Inicio de pruebas - muchos defectos
            'pruebas_ejecutadas': 50,
            'pruebas_exitosas': 35,
            'pruebas_fallidas': 15,
            'defectos_encontrados': 18,
            'defectos_criticos': 5,
            'defectos_mayores': 8,
            'defectos_menores': 5,
            'tiempo_ejecucion': 52.3,
            'cobertura_codigo': 65.5
        },
        2: {  # Día 2: Correcciones iniciales
            'pruebas_ejecutadas': 75,
            'pruebas_exitosas': 58,
            'pruebas_fallidas': 17,
            'defectos_encontrados': 22,
            'defectos_criticos': 3,
            'defectos_mayores': 11,
            'defectos_menores': 8,
            'tiempo_ejecucion': 48.7,
            'cobertura_codigo': 72.3
        },
        3: {  # Día 3: Estabilización
            'pruebas_ejecutadas': 95,
            'pruebas_exitosas': 78,
            'pruebas_fallidas': 17,
            'defectos_encontrados': 20,
            'defectos_criticos': 2,
            'defectos_mayores': 9,
            'defectos_menores': 9,
            'tiempo_ejecucion': 45.2,
            'cobertura_codigo': 78.9
        },
        4: {  # Día 4: Mejora continua
            'pruebas_ejecutadas': 110,
            'pruebas_exitosas': 97,
            'pruebas_fallidas': 13,
            'defectos_encontrados': 15,
            'defectos_criticos': 1,
            'defectos_mayores': 6,
            'defectos_menores': 8,
            'tiempo_ejecucion': 43.8,
            'cobertura_codigo': 83.7
        },
        5: {  # Día 5: Casi listo para producción
            'pruebas_ejecutadas': 125,
            'pruebas_exitosas': 115,
            'pruebas_fallidas': 10,
            'defectos_encontrados': 11,
            'defectos_criticos': 0,
            'defectos_mayores': 4,
            'defectos_menores': 7,
            'tiempo_ejecucion': 42.1,
            'cobertura_codigo': 87.2
        }
    }
    
    return datasets.get(dia, datasets[5])


def simular_5_dias_ejecucion():
    """
    Simula 5 días completos de ejecución de pruebas
    """
    print("=" * 80)
    print("SIMULACIÓN DE 5 DÍAS DE EJECUCIÓN DE PRUEBAS")
    print("Sistema de Reservas de Hotel")
    print("=" * 80)
    print()
    
    # Inicializar sistema de métricas
    metricas = MetricasTesting("Hotel Reservas - Simulación 5 Días")
    
    # Simular cada día
    for dia in range(1, 6):
        print(f"\n{'='*80}")
        print(f"DÍA {dia} - {datetime.now().strftime('%d/%m/%Y')}")
        print(f"{'='*80}")
        
        # Obtener dataset del día
        datos_dia = generar_dataset_dia(dia)
        
        # Mostrar datos del día
        print(f"\n📊 DATOS DEL DÍA {dia}:")
        print(f"   Pruebas Ejecutadas: {datos_dia['pruebas_ejecutadas']}")
        print(f"   Pruebas Exitosas: {datos_dia['pruebas_exitosas']}")
        print(f"   Pruebas Fallidas: {datos_dia['pruebas_fallidas']}")
        print(f"   Defectos Encontrados: {datos_dia['defectos_encontrados']}")
        print(f"   - Críticos: {datos_dia['defectos_criticos']}")
        print(f"   - Mayores: {datos_dia['defectos_mayores']}")
        print(f"   - Menores: {datos_dia['defectos_menores']}")
        print(f"   Tiempo Ejecución: {datos_dia['tiempo_ejecucion']} min")
        print(f"   Cobertura: {datos_dia['cobertura_codigo']}%")
        
        # Agregar datos al sistema de métricas
        metricas.agregar_datos_dia(dia, datos_dia)
        
        # Calcular métricas del día
        print(f"\n📈 MÉTRICAS CALCULADAS:")
        
        # 1. Cobertura
        cobertura = metricas.calcular_cobertura(
            int(datos_dia['cobertura_codigo'] * 10),
            1000
        )
        print(f"   1. Cobertura: {cobertura['cobertura_porcentaje']}% - [{cobertura['estado']}]")
        
        # 2. Tasa de éxito
        tasa_exito = metricas.calcular_tasa_exito(
            datos_dia['pruebas_exitosas'],
            datos_dia['pruebas_ejecutadas']
        )
        print(f"   2. Tasa Éxito: {tasa_exito['tasa_exito']}% - [{tasa_exito['estado']}]")
        
        # 3. Densidad de defectos
        densidad = metricas.calcular_densidad_defectos(
            datos_dia['defectos_encontrados'],
            1.0
        )
        print(f"   3. Densidad Defectos: {densidad['densidad']} - [{densidad['estado']}]")
        
        # 4. Efectividad
        efectividad = metricas.calcular_efectividad_pruebas(
            datos_dia['defectos_encontrados'],
            45  # Supongamos 45 defectos totales en el sistema
        )
        print(f"   4. Efectividad: {efectividad['efectividad']}% - [{efectividad['estado']}]")
        
        # 5. Severidad
        severidad = metricas.calcular_distribucion_severidad(
            datos_dia['defectos_criticos'],
            datos_dia['defectos_mayores'],
            datos_dia['defectos_menores']
        )
        print(f"   5. Distribución Severidad: C:{severidad['criticos']} M:{severidad['mayores']} m:{severidad['menores']} - [{severidad['estado']}]")
        
        # 6. Velocidad
        velocidad = metricas.calcular_velocidad_resolucion(
            datos_dia['defectos_encontrados'],
            dia
        )
        print(f"   6. Velocidad Resolución: {velocidad['velocidad']} defectos/día - [{velocidad['estado']}]")
        
        # 7. Eficiencia tiempo
        eficiencia = metricas.calcular_eficiencia_tiempo(
            datos_dia['tiempo_ejecucion'],
            45.0
        )
        print(f"   7. Eficiencia Tiempo: {eficiencia['eficiencia']}% - [{eficiencia['estado']}]")
        
        # 8. Índice de calidad
        indice = metricas.calcular_indice_calidad(
            datos_dia['cobertura_codigo'],
            tasa_exito['tasa_exito'],
            densidad['densidad']
        )
        print(f"   8. Índice Calidad: {indice['indice_calidad']}% ({indice['nivel']}) - [{indice['estado']}]")
        
        # Detección de tendencias (a partir del día 2)
        if dia >= 2:
            print(f"\n📉 ANÁLISIS DE TENDENCIAS:")
            
            tendencia_defectos = metricas.detectar_tendencias('defectos_encontrados')
            print(f"   Defectos: {tendencia_defectos['tendencia']} {tendencia_defectos['direccion']}")
            
            tendencia_cobertura = metricas.detectar_tendencias('cobertura_codigo')
            print(f"   Cobertura: {tendencia_cobertura['tendencia']} {tendencia_cobertura['direccion']}")
            
            tendencia_exito = metricas.detectar_tendencias('pruebas_exitosas')
            print(f"   Pruebas Exitosas: {tendencia_exito['tendencia']} {tendencia_exito['direccion']}")
        
        # Criterios de salida (a partir del día 3)
        if dia >= 3:
            print(f"\n🎯 CRITERIOS DE SALIDA:")
            criterios = metricas.criterios_salida()
            print(f"   Estado: {criterios['estado']}")
            print(f"   Criterios Cumplidos: {criterios['criterios_cumplidos']}/{criterios['criterios_totales']} ({criterios['porcentaje_cumplimiento']}%)")
            print(f"   Listo para Liberar: {'✓ SÍ' if criterios['listo_para_liberar'] else '✗ NO'}")
        
        # Guardar snapshot del día
        metricas.guardar_snapshot(dia)
        print(f"\n💾 Snapshot del día {dia} guardado")
    
    # Generar reporte final
    print(f"\n\n{'='*80}")
    print("GENERANDO REPORTE FINAL Y VISUALIZACIONES")
    print(f"{'='*80}\n")
    
    # Exportar datos
    metricas.exportar_datos('./data')
    
    # Generar dashboard
    dashboard = DashboardMetricas(metricas)
    
    # Crear directorio para gráficos
    os.makedirs('./frontend/static', exist_ok=True)
    
    # Generar todos los gráficos
    print("\n📊 Generando gráficos...")
    dashboard.generar_dashboard_completo()
    dashboard.generar_graficos_individuales()
    dashboard.generar_reporte_pdf_style()
    
    # Generar reporte JSON
    reporte = metricas.generar_reporte_completo()
    with open('./data/reporte_final.json', 'w', encoding='utf-8') as f:
        # Usar default parameter para convertir tipos no serializables
        json.dump(reporte, f, indent=4, ensure_ascii=False, default=lambda o: 
            int(o) if isinstance(o, (np.integer,)) else
            float(o) if isinstance(o, (np.floating,)) else
            bool(o) if isinstance(o, np.bool_) else
            str(o))
    print("✓ Reporte JSON generado: ./data/reporte_final.json")
    
    # Resumen final
    print(f"\n\n{'='*80}")
    print("RESUMEN DE LA SIMULACIÓN")
    print(f"{'='*80}")
    
    criterios_final = metricas.criterios_salida()
    
    print(f"\n🎯 ESTADO FINAL DEL PROYECTO:")
    print(f"   Estado: {criterios_final['estado']}")
    print(f"   Listo para Liberar: {'✓ SÍ' if criterios_final['listo_para_liberar'] else '✗ NO'}")
    print(f"   Criterios Cumplidos: {criterios_final['criterios_cumplidos']}/{criterios_final['criterios_totales']}")
    
    print(f"\n📊 ESTADÍSTICAS GENERALES:")
    total_pruebas = metricas.datos_historicos['pruebas_ejecutadas'].sum()
    total_defectos = metricas.datos_historicos['defectos_encontrados'].sum()
    print(f"   Total de Pruebas Ejecutadas: {int(total_pruebas)}")
    print(f"   Total de Defectos Encontrados: {int(total_defectos)}")
    print(f"   Días de Simulación: 5")
    
    print(f"\n📁 ARCHIVOS GENERADOS:")
    print(f"   ├─ ./data/metricas_historicas.csv")
    print(f"   ├─ ./data/snapshots_metricas.json")
    print(f"   ├─ ./data/reporte_final.json")
    print(f"   ├─ ./frontend/static/dashboard_metricas.png")
    print(f"   ├─ ./frontend/static/grafico_defectos.png")
    print(f"   ├─ ./frontend/static/grafico_cobertura.png")
    print(f"   ├─ ./frontend/static/grafico_severidad.png")
    print(f"   ├─ ./frontend/static/semaforos_estado.png")
    print(f"   └─ ./frontend/static/reporte_completo.png")
    
    print(f"\n{'='*80}")
    print("✓ SIMULACIÓN COMPLETADA EXITOSAMENTE")
    print(f"{'='*80}\n")
    
    return metricas


if __name__ == "__main__":
    simular_5_dias_ejecucion()
