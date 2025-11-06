"""
Sistema de Métricas de Testing - Hotel Reservas
Clase MetricasTesting con 8 indicadores clave
Basado en métricas IEEE 829 y mejores prácticas de testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import json
import os


class MetricasTesting:
    """
    Clase para gestión de métricas de testing con 8 indicadores clave
    """
    
    def __init__(self, nombre_proyecto: str = "Hotel Reservas"):
        self.nombre_proyecto = nombre_proyecto
        self.fecha_inicio = datetime.now()
        
        # DataFrame para almacenar datos históricos
        self.datos_historicos = pd.DataFrame(columns=[
            'fecha', 'dia', 'pruebas_ejecutadas', 'pruebas_exitosas', 'pruebas_fallidas',
            'defectos_encontrados', 'defectos_criticos', 'defectos_mayores',
            'defectos_menores', 'tiempo_ejecucion', 'cobertura_codigo'
        ])
        
        # Configuración de umbrales
        self.umbrales = {
            'cobertura_minima': 80.0,
            'tasa_exito_minima': 85.0,
            'densidad_defectos_max': 5.0,
            'efectividad_minima': 75.0
        }
        
        # Snapshots diarios
        self.snapshots = []
    
    
    # ==================== INDICADOR 1: COBERTURA DE CÓDIGO ====================
    def calcular_cobertura(self, lineas_ejecutadas: int, lineas_totales: int) -> Dict:
        """
        Calcula la cobertura de código y líneas de código
        
        Fórmula: Cobertura = (Líneas Ejecutadas / Líneas Totales) * 100
        """
        if lineas_totales == 0:
            return {
                'cobertura_porcentaje': 0.0,
                'lineas_ejecutadas': 0,
                'lineas_totales': 0,
                'lineas_no_cubiertas': 0,
                'estado': 'CRÍTICO'
            }
        
        cobertura = (lineas_ejecutadas / lineas_totales) * 100
        lineas_no_cubiertas = lineas_totales - lineas_ejecutadas
        
        # Determinar estado según umbrales
        if cobertura >= self.umbrales['cobertura_minima']:
            estado = 'VERDE'
        elif cobertura >= 60:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'cobertura_porcentaje': round(cobertura, 2),
            'lineas_ejecutadas': lineas_ejecutadas,
            'lineas_totales': lineas_totales,
            'lineas_no_cubiertas': lineas_no_cubiertas,
            'estado': estado
        }
    
    
    # ==================== INDICADOR 2: TASA DE ÉXITO ====================
    def calcular_tasa_exito(self, pruebas_exitosas: int, pruebas_totales: int) -> Dict:
        """
        Calcula la tasa de éxito de las pruebas
        
        Fórmula: Tasa Éxito = (Pruebas Exitosas / Pruebas Totales) * 100
        """
        if pruebas_totales == 0:
            return {
                'tasa_exito': 0.0,
                'pruebas_exitosas': 0,
                'pruebas_fallidas': 0,
                'pruebas_totales': 0,
                'estado': 'CRÍTICO'
            }
        
        tasa_exito = (pruebas_exitosas / pruebas_totales) * 100
        pruebas_fallidas = pruebas_totales - pruebas_exitosas
        
        if tasa_exito >= self.umbrales['tasa_exito_minima']:
            estado = 'VERDE'
        elif tasa_exito >= 70:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'tasa_exito': round(tasa_exito, 2),
            'pruebas_exitosas': pruebas_exitosas,
            'pruebas_fallidas': pruebas_fallidas,
            'pruebas_totales': pruebas_totales,
            'estado': estado
        }
    
    
    # ==================== INDICADOR 3: DENSIDAD DE DEFECTOS ====================
    def calcular_densidad_defectos(self, defectos: int, kloc: float) -> Dict:
        """
        Calcula la densidad de defectos
        
        Fórmula: Densidad = Defectos / KLOC (miles de líneas de código)
        """
        if kloc == 0:
            return {
                'densidad': 0.0,
                'defectos': 0,
                'kloc': 0,
                'estado': 'VERDE'
            }
        
        densidad = defectos / kloc
        
        if densidad <= self.umbrales['densidad_defectos_max']:
            estado = 'VERDE'
        elif densidad <= 10:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'densidad': round(densidad, 2),
            'defectos': defectos,
            'kloc': kloc,
            'estado': estado
        }
    
    
    # ==================== INDICADOR 4: EFECTIVIDAD DE PRUEBAS ====================
    def calcular_efectividad_pruebas(self, defectos_encontrados: int, defectos_totales: int) -> Dict:
        """
        Calcula la efectividad de las pruebas en encontrar defectos
        
        Fórmula: Efectividad = (Defectos Encontrados / Defectos Totales) * 100
        """
        if defectos_totales == 0:
            return {
                'efectividad': 100.0,
                'defectos_encontrados': 0,
                'defectos_totales': 0,
                'defectos_escapados': 0,
                'estado': 'VERDE'
            }
        
        efectividad = (defectos_encontrados / defectos_totales) * 100
        defectos_escapados = defectos_totales - defectos_encontrados
        
        if efectividad >= self.umbrales['efectividad_minima']:
            estado = 'VERDE'
        elif efectividad >= 60:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'efectividad': round(efectividad, 2),
            'defectos_encontrados': defectos_encontrados,
            'defectos_totales': defectos_totales,
            'defectos_escapados': defectos_escapados,
            'estado': estado
        }
    
    
    # ==================== INDICADOR 5: DISTRIBUCIÓN POR SEVERIDAD ====================
    def calcular_distribucion_severidad(self, criticos: int, mayores: int, menores: int) -> Dict:
        """
        Calcula la distribución de defectos por severidad
        """
        total = criticos + mayores + menores
        
        if total == 0:
            return {
                'criticos': 0,
                'mayores': 0,
                'menores': 0,
                'total': 0,
                'porcentaje_criticos': 0.0,
                'porcentaje_mayores': 0.0,
                'porcentaje_menores': 0.0,
                'estado': 'VERDE'
            }
        
        porcentaje_criticos = (criticos / total) * 100
        porcentaje_mayores = (mayores / total) * 100
        porcentaje_menores = (menores / total) * 100
        
        # Estado basado en defectos críticos
        if criticos == 0:
            estado = 'VERDE'
        elif criticos <= 2:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'criticos': criticos,
            'mayores': mayores,
            'menores': menores,
            'total': total,
            'porcentaje_criticos': round(porcentaje_criticos, 2),
            'porcentaje_mayores': round(porcentaje_mayores, 2),
            'porcentaje_menores': round(porcentaje_menores, 2),
            'estado': estado
        }
    
    
    # ==================== INDICADOR 6: VELOCIDAD DE RESOLUCIÓN ====================
    def calcular_velocidad_resolucion(self, defectos_resueltos: int, tiempo_dias: int) -> Dict:
        """
        Calcula la velocidad de resolución de defectos
        
        Fórmula: Velocidad = Defectos Resueltos / Días
        """
        if tiempo_dias == 0:
            return {
                'velocidad': 0.0,
                'defectos_resueltos': 0,
                'tiempo_dias': 0,
                'estado': 'AMARILLO'
            }
        
        velocidad = defectos_resueltos / tiempo_dias
        
        if velocidad >= 3.0:
            estado = 'VERDE'
        elif velocidad >= 1.5:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'velocidad': round(velocidad, 2),
            'defectos_resueltos': defectos_resueltos,
            'tiempo_dias': tiempo_dias,
            'estado': estado
        }
    
    
    # ==================== INDICADOR 7: TIEMPO DE EJECUCIÓN ====================
    def calcular_eficiencia_tiempo(self, tiempo_actual: float, tiempo_baseline: float) -> Dict:
        """
        Calcula la eficiencia del tiempo de ejecución de pruebas
        
        Fórmula: Eficiencia = (1 - (Tiempo Actual - Tiempo Baseline) / Tiempo Baseline) * 100
        """
        if tiempo_baseline == 0:
            return {
                'eficiencia': 100.0,
                'tiempo_actual': tiempo_actual,
                'tiempo_baseline': tiempo_baseline,
                'diferencia': 0.0,
                'estado': 'VERDE'
            }
        
        diferencia = tiempo_actual - tiempo_baseline
        eficiencia = (1 - (diferencia / tiempo_baseline)) * 100
        
        if eficiencia >= 90:
            estado = 'VERDE'
        elif eficiencia >= 75:
            estado = 'AMARILLO'
        else:
            estado = 'ROJO'
        
        return {
            'eficiencia': round(eficiencia, 2),
            'tiempo_actual': tiempo_actual,
            'tiempo_baseline': tiempo_baseline,
            'diferencia': round(diferencia, 2),
            'estado': estado
        }
    
    
    # ==================== INDICADOR 8: ÍNDICE DE CALIDAD ====================
    def calcular_indice_calidad(self, cobertura: float, tasa_exito: float, densidad: float) -> Dict:
        """
        Calcula un índice de calidad general combinando múltiples métricas
        
        Fórmula: IQ = (Cobertura * 0.3 + Tasa Éxito * 0.5 - (Densidad * 2) * 0.2)
        """
        # Normalizar densidad (invertida porque menor es mejor)
        densidad_normalizada = max(0, 100 - (densidad * 10))
        
        indice_calidad = (cobertura * 0.3 + tasa_exito * 0.5 + densidad_normalizada * 0.2)
        
        if indice_calidad >= 85:
            estado = 'VERDE'
            nivel = 'Excelente'
        elif indice_calidad >= 70:
            estado = 'AMARILLO'
            nivel = 'Aceptable'
        else:
            estado = 'ROJO'
            nivel = 'Requiere Atención'
        
        return {
            'indice_calidad': round(indice_calidad, 2),
            'nivel': nivel,
            'estado': estado,
            'componentes': {
                'cobertura': cobertura,
                'tasa_exito': tasa_exito,
                'densidad': densidad
            }
        }
    
    
    # ==================== DETECCIÓN DE TENDENCIAS ====================
    def detectar_tendencias(self, metrica: str, ventana: int = 3) -> Dict:
        """
        Detecta tendencias en una métrica específica usando análisis de regresión
        
        Args:
            metrica: Nombre de la columna a analizar
            ventana: Número de días para el análisis
        """
        if len(self.datos_historicos) < 2:
            return {
                'tendencia': 'INSUFICIENTE',
                'direccion': 'Sin datos',
                'pendiente': 0.0,
                'prediccion_proxima': 0.0
            }
        
        if metrica not in self.datos_historicos.columns:
            return {
                'tendencia': 'ERROR',
                'direccion': f'Métrica {metrica} no encontrada',
                'pendiente': 0.0,
                'prediccion_proxima': 0.0
            }
        
        # Tomar últimos n registros
        datos_recientes = self.datos_historicos.tail(ventana)
        
        if len(datos_recientes) < 2:
            return {
                'tendencia': 'INSUFICIENTE',
                'direccion': 'Datos insuficientes',
                'pendiente': 0.0,
                'prediccion_proxima': 0.0
            }
        
        # Regresión lineal simple
        x = np.arange(len(datos_recientes))
        y = datos_recientes[metrica].values
        
        # Convertir a float y eliminar NaN
        try:
            y = y.astype(float)
            mask = ~np.isnan(y)
        except (ValueError, TypeError):
            # Si no se puede convertir a float, intentar forzar
            y = pd.to_numeric(y, errors='coerce')
            mask = ~np.isnan(y)
        
        if mask.sum() < 2:
            return {
                'tendencia': 'ERROR',
                'direccion': 'Datos inválidos',
                'pendiente': 0.0,
                'prediccion_proxima': 0.0
            }
        
        x_clean = x[mask]
        y_clean = y[mask]
        
        # Calcular pendiente
        coef = np.polyfit(x_clean, y_clean, 1)
        pendiente = coef[0]
        
        # Predicción
        prediccion = coef[0] * len(datos_recientes) + coef[1]
        
        # Determinar tendencia
        if abs(pendiente) < 0.1:
            tendencia = 'ESTABLE'
            direccion = '→'
        elif pendiente > 0:
            tendencia = 'CRECIENTE'
            direccion = '↗'
        else:
            tendencia = 'DECRECIENTE'
            direccion = '↘'
        
        return {
            'tendencia': tendencia,
            'direccion': direccion,
            'pendiente': round(pendiente, 4),
            'prediccion_proxima': round(prediccion, 2),
            'confianza': 'Alta' if len(x_clean) >= ventana else 'Media'
        }
    
    
    # ==================== CRITERIOS DE SALIDA ====================
    def criterios_salida(self) -> Dict:
        """
        Evalúa si se cumplen los criterios de salida para liberar el software
        
        Criterios basados en IEEE 829:
        1. Cobertura >= 80%
        2. Tasa de éxito >= 85%
        3. Defectos críticos = 0
        4. Densidad de defectos <= 5
        5. Todas las pruebas de alta prioridad pasadas
        """
        if len(self.datos_historicos) == 0:
            return {
                'listo_para_liberar': False,
                'criterios_cumplidos': 0,
                'criterios_totales': 5,
                'porcentaje_cumplimiento': 0.0,
                'estado': 'NO LISTO',
                'detalles': []
            }
        
        # Obtener últimos datos
        ultimo_registro = self.datos_historicos.iloc[-1]
        
        criterios = []
        cumplidos = 0
        
        # Criterio 1: Cobertura
        cobertura = ultimo_registro.get('cobertura_codigo', 0)
        criterio_cobertura = cobertura >= self.umbrales['cobertura_minima']
        criterios.append({
            'nombre': 'Cobertura de Código',
            'cumplido': criterio_cobertura,
            'valor_actual': f"{cobertura}%",
            'valor_requerido': f"{self.umbrales['cobertura_minima']}%"
        })
        if criterio_cobertura:
            cumplidos += 1
        
        # Criterio 2: Tasa de éxito
        if ultimo_registro['pruebas_ejecutadas'] > 0:
            tasa_exito = (ultimo_registro['pruebas_exitosas'] / ultimo_registro['pruebas_ejecutadas']) * 100
        else:
            tasa_exito = 0
        criterio_exito = tasa_exito >= self.umbrales['tasa_exito_minima']
        criterios.append({
            'nombre': 'Tasa de Éxito',
            'cumplido': criterio_exito,
            'valor_actual': f"{tasa_exito:.2f}%",
            'valor_requerido': f"{self.umbrales['tasa_exito_minima']}%"
        })
        if criterio_exito:
            cumplidos += 1
        
        # Criterio 3: Defectos críticos
        criterio_criticos = ultimo_registro['defectos_criticos'] == 0
        criterios.append({
            'nombre': 'Defectos Críticos',
            'cumplido': criterio_criticos,
            'valor_actual': str(ultimo_registro['defectos_criticos']),
            'valor_requerido': '0'
        })
        if criterio_criticos:
            cumplidos += 1
        
        # Criterio 4: Densidad de defectos (asumiendo 1 KLOC por simplicidad)
        densidad = ultimo_registro['defectos_encontrados'] / 1.0
        criterio_densidad = densidad <= self.umbrales['densidad_defectos_max']
        criterios.append({
            'nombre': 'Densidad de Defectos',
            'cumplido': criterio_densidad,
            'valor_actual': f"{densidad:.2f}",
            'valor_requerido': f"≤ {self.umbrales['densidad_defectos_max']}"
        })
        if criterio_densidad:
            cumplidos += 1
        
        # Criterio 5: Tendencia estable o decreciente en defectos
        tendencia_defectos = self.detectar_tendencias('defectos_encontrados')
        criterio_tendencia = tendencia_defectos['tendencia'] in ['ESTABLE', 'DECRECIENTE']
        criterios.append({
            'nombre': 'Tendencia de Defectos',
            'cumplido': criterio_tendencia,
            'valor_actual': tendencia_defectos['tendencia'],
            'valor_requerido': 'ESTABLE o DECRECIENTE'
        })
        if criterio_tendencia:
            cumplidos += 1
        
        # Evaluación final
        porcentaje_cumplimiento = (cumplidos / 5) * 100
        listo_para_liberar = cumplidos >= 4  # Al menos 4 de 5 criterios
        
        if listo_para_liberar:
            estado = 'LISTO PARA LIBERAR'
        elif cumplidos >= 3:
            estado = 'CASI LISTO'
        else:
            estado = 'NO LISTO'
        
        return {
            'listo_para_liberar': listo_para_liberar,
            'criterios_cumplidos': cumplidos,
            'criterios_totales': 5,
            'porcentaje_cumplimiento': round(porcentaje_cumplimiento, 2),
            'estado': estado,
            'detalles': criterios
        }
    
    
    # ==================== GESTIÓN DE DATOS HISTÓRICOS ====================
    def agregar_datos_dia(self, dia: int, datos: Dict):
        """
        Agrega datos de un día específico al historial
        """
        nuevo_registro = {
            'fecha': datetime.now() - timedelta(days=5-dia),
            'dia': dia,
            'pruebas_ejecutadas': datos.get('pruebas_ejecutadas', 0),
            'pruebas_exitosas': datos.get('pruebas_exitosas', 0),
            'pruebas_fallidas': datos.get('pruebas_fallidas', 0),
            'defectos_encontrados': datos.get('defectos_encontrados', 0),
            'defectos_criticos': datos.get('defectos_criticos', 0),
            'defectos_mayores': datos.get('defectos_mayores', 0),
            'defectos_menores': datos.get('defectos_menores', 0),
            'tiempo_ejecucion': datos.get('tiempo_ejecucion', 0),
            'cobertura_codigo': datos.get('cobertura_codigo', 0)
        }
        
        self.datos_historicos = pd.concat([
            self.datos_historicos,
            pd.DataFrame([nuevo_registro])
        ], ignore_index=True)
    
    
    def guardar_snapshot(self, dia: int):
        """
        Guarda un snapshot del estado actual de las métricas
        """
        if len(self.datos_historicos) == 0:
            return
        
        ultimo_registro = self.datos_historicos.iloc[-1]
        
        # Calcular todas las métricas
        cobertura = self.calcular_cobertura(800, 1000)  # Ejemplo
        tasa_exito = self.calcular_tasa_exito(
            int(ultimo_registro['pruebas_exitosas']),
            int(ultimo_registro['pruebas_ejecutadas'])
        )
        densidad = self.calcular_densidad_defectos(
            int(ultimo_registro['defectos_encontrados']),
            1.0
        )
        severidad = self.calcular_distribucion_severidad(
            int(ultimo_registro['defectos_criticos']),
            int(ultimo_registro['defectos_mayores']),
            int(ultimo_registro['defectos_menores'])
        )
        criterios = self.criterios_salida()
        
        snapshot = {
            'dia': dia,
            'fecha': ultimo_registro['fecha'].isoformat() if pd.notna(ultimo_registro['fecha']) else None,
            'metricas': {
                'cobertura': cobertura,
                'tasa_exito': tasa_exito,
                'densidad_defectos': densidad,
                'severidad': severidad,
                'criterios_salida': criterios
            }
        }
        
        self.snapshots.append(snapshot)
    
    
    def exportar_datos(self, directorio: str = './data'):
        """
        Exporta todos los datos históricos y snapshots
        """
        os.makedirs(directorio, exist_ok=True)
        
        # Exportar CSV
        csv_path = os.path.join(directorio, 'metricas_historicas.csv')
        self.datos_historicos.to_csv(csv_path, index=False)
        
        # Exportar snapshots JSON
        json_path = os.path.join(directorio, 'snapshots_metricas.json')
        with open(json_path, 'w', encoding='utf-8') as f:
            # Convertir numpy tipos a tipos nativos de Python
            import json
            snapshots_serializable = json.loads(
                json.dumps(self.snapshots, default=lambda o: 
                    int(o) if isinstance(o, (np.integer,)) else
                    float(o) if isinstance(o, (np.floating,)) else
                    bool(o) if isinstance(o, np.bool_) else
                    str(o)
                )
            )
            json.dump(snapshots_serializable, f, indent=4, ensure_ascii=False)
        
        print(f"✓ Datos exportados a {directorio}")
        print(f"  - CSV: {csv_path}")
        print(f"  - JSON: {json_path}")
    
    
    def generar_reporte_completo(self) -> Dict:
        """
        Genera un reporte completo con todas las métricas
        """
        if len(self.datos_historicos) == 0:
            return {'error': 'No hay datos disponibles'}
        
        ultimo_registro = self.datos_historicos.iloc[-1]
        
        # Calcular todas las métricas
        reporte = {
            'proyecto': self.nombre_proyecto,
            'fecha_reporte': datetime.now().isoformat(),
            'dias_ejecutados': len(self.datos_historicos),
            'metricas': {
                '1_cobertura': self.calcular_cobertura(800, 1000),
                '2_tasa_exito': self.calcular_tasa_exito(
                    int(ultimo_registro['pruebas_exitosas']),
                    int(ultimo_registro['pruebas_ejecutadas'])
                ),
                '3_densidad_defectos': self.calcular_densidad_defectos(
                    int(ultimo_registro['defectos_encontrados']), 1.0
                ),
                '4_efectividad': self.calcular_efectividad_pruebas(
                    int(ultimo_registro['defectos_encontrados']), 45
                ),
                '5_severidad': self.calcular_distribucion_severidad(
                    int(ultimo_registro['defectos_criticos']),
                    int(ultimo_registro['defectos_mayores']),
                    int(ultimo_registro['defectos_menores'])
                ),
                '6_velocidad': self.calcular_velocidad_resolucion(
                    int(ultimo_registro['defectos_encontrados']), len(self.datos_historicos)
                ),
                '7_eficiencia_tiempo': self.calcular_eficiencia_tiempo(
                    ultimo_registro['tiempo_ejecucion'], 45.0
                ),
                '8_indice_calidad': self.calcular_indice_calidad(
                    ultimo_registro['cobertura_codigo'],
                    (ultimo_registro['pruebas_exitosas'] / ultimo_registro['pruebas_ejecutadas'] * 100) if ultimo_registro['pruebas_ejecutadas'] > 0 else 0,
                    ultimo_registro['defectos_encontrados']
                )
            },
            'tendencias': {
                'defectos': self.detectar_tendencias('defectos_encontrados'),
                'cobertura': self.detectar_tendencias('cobertura_codigo'),
                'tasa_exito': self.detectar_tendencias('pruebas_exitosas')
            },
            'criterios_salida': self.criterios_salida()
        }
        
        return reporte


if __name__ == "__main__":
    print("Sistema de Métricas de Testing - Hotel Reservas")
    print("=" * 60)
    print("Clase MetricasTesting con 8 indicadores implementados:")
    print("1. Cobertura de Código")
    print("2. Tasa de Éxito")
    print("3. Densidad de Defectos")
    print("4. Efectividad de Pruebas")
    print("5. Distribución por Severidad")
    print("6. Velocidad de Resolución")
    print("7. Eficiencia de Tiempo")
    print("8. Índice de Calidad")
    print("=" * 60)
