"""
Dashboard de Métricas con Matplotlib
Genera gráficos de tendencias y semáforos de estado
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd
from datetime import datetime
import os


class DashboardMetricas:
    """
    Generador de dashboard visual con gráficos y semáforos
    """
    
    def __init__(self, metricas_sistema):
        self.metricas = metricas_sistema
        self.colores = {
            'VERDE': '#2ecc71',
            'AMARILLO': '#f39c12',
            'ROJO': '#e74c3c',
            'AZUL': '#3498db',
            'GRIS': '#95a5a6'
        }
    
    
    def crear_semaforo(self, ax, estado: str, titulo: str, valor: str):
        """
        Crea un indicador tipo semáforo
        """
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        
        # Círculo del semáforo
        color = self.colores.get(estado, self.colores['GRIS'])
        circulo = patches.Circle((0.5, 0.6), 0.3, color=color, ec='black', linewidth=2)
        ax.add_patch(circulo)
        
        # Título
        ax.text(0.5, 0.95, titulo, ha='center', va='top', fontsize=11, fontweight='bold')
        
        # Valor
        ax.text(0.5, 0.6, valor, ha='center', va='center', fontsize=14, fontweight='bold', color='white')
        
        # Estado
        ax.text(0.5, 0.15, estado, ha='center', va='center', fontsize=10, fontweight='bold', color=color)
    
    
    def grafico_tendencia_lineal(self, ax, datos: pd.DataFrame, columna: str, titulo: str, color: str):
        """
        Crea un gráfico de tendencia lineal
        """
        if len(datos) == 0 or columna not in datos.columns:
            ax.text(0.5, 0.5, 'Sin datos', ha='center', va='center', transform=ax.transAxes)
            ax.set_title(titulo, fontweight='bold')
            return
        
        x = datos['dia'].values.astype(float)
        y = datos[columna].values.astype(float)
        
        # Línea principal
        ax.plot(x, y, marker='o', linewidth=2, markersize=8, color=color, label='Valor')
        
        # Línea de tendencia
        if len(x) > 1:
            z = np.polyfit(x, y, 1)
            p = np.poly1d(z)
            ax.plot(x, p(x), linestyle='--', color='red', linewidth=1.5, alpha=0.7, label='Tendencia')
        
        ax.set_xlabel('Día', fontweight='bold')
        ax.set_ylabel('Valor', fontweight='bold')
        ax.set_title(titulo, fontweight='bold', fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.legend(loc='best')
    
    
    def grafico_barras_apiladas(self, ax, datos: pd.DataFrame, titulo: str):
        """
        Crea un gráfico de barras apiladas para defectos por severidad
        """
        if len(datos) == 0:
            ax.text(0.5, 0.5, 'Sin datos', ha='center', va='center', transform=ax.transAxes)
            ax.set_title(titulo, fontweight='bold')
            return
        
        dias = datos['dia'].values.astype(float)
        criticos = datos['defectos_criticos'].values.astype(float)
        mayores = datos['defectos_mayores'].values.astype(float)
        menores = datos['defectos_menores'].values.astype(float)
        
        width = 0.6
        ax.bar(dias, criticos, width, label='Críticos', color=self.colores['ROJO'])
        ax.bar(dias, mayores, width, bottom=criticos, label='Mayores', color=self.colores['AMARILLO'])
        ax.bar(dias, menores, width, bottom=criticos+mayores, label='Menores', color=self.colores['VERDE'])
        
        ax.set_xlabel('Día', fontweight='bold')
        ax.set_ylabel('Cantidad', fontweight='bold')
        ax.set_title(titulo, fontweight='bold', fontsize=12)
        ax.legend(loc='best')
        ax.grid(True, alpha=0.3, axis='y')
    
    
    def grafico_pastel(self, ax, valores: dict, titulo: str):
        """
        Crea un gráfico de pastel
        """
        if not valores or sum(valores.values()) == 0:
            ax.text(0.5, 0.5, 'Sin datos', ha='center', va='center', transform=ax.transAxes)
            ax.set_title(titulo, fontweight='bold')
            return
        
        labels = list(valores.keys())
        sizes = list(valores.values())
        colors = [self.colores['ROJO'], self.colores['AMARILLO'], self.colores['VERDE']]
        
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                            colors=colors, startangle=90)
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title(titulo, fontweight='bold', fontsize=12)
    
    
    def grafico_velocimetro(self, ax, valor: float, titulo: str, minimo: float = 0, maximo: float = 100):
        """
        Crea un gráfico tipo velocímetro
        """
        ax.set_xlim(-1.1, 1.1)
        ax.set_ylim(-0.1, 1.1)
        ax.axis('off')
        
        # Arco del velocímetro
        theta = np.linspace(0, np.pi, 100)
        x = np.cos(theta)
        y = np.sin(theta)
        
        # Zonas de color
        n_sections = 3
        section_angles = np.linspace(0, np.pi, n_sections + 1)
        section_colors = [self.colores['ROJO'], self.colores['AMARILLO'], self.colores['VERDE']]
        
        for i in range(n_sections):
            theta_section = np.linspace(section_angles[i], section_angles[i+1], 50)
            x_section = np.cos(theta_section)
            y_section = np.sin(theta_section)
            
            # Añadir el centro
            x_fill = np.concatenate([[0], x_section, [0]])
            y_fill = np.concatenate([[0], y_section, [0]])
            
            ax.fill(x_fill, y_fill, color=section_colors[i], alpha=0.3)
        
        # Aguja
        valor_normalizado = (valor - minimo) / (maximo - minimo)
        angulo = np.pi * (1 - valor_normalizado)
        
        ax.plot([0, 0.8*np.cos(angulo)], [0, 0.8*np.sin(angulo)], 
                color='black', linewidth=3)
        ax.plot(0, 0, 'o', color='black', markersize=10)
        
        # Valor
        ax.text(0, -0.2, f'{valor:.1f}%', ha='center', va='top', 
                fontsize=16, fontweight='bold')
        
        # Título
        ax.text(0, 1.05, titulo, ha='center', va='bottom', 
                fontsize=11, fontweight='bold')
    
    
    def generar_dashboard_completo(self, output_dir: str = './frontend/static'):
        """
        Genera el dashboard completo con todos los gráficos
        """
        os.makedirs(output_dir, exist_ok=True)
        
        if len(self.metricas.datos_historicos) == 0:
            print("⚠ No hay datos históricos para generar el dashboard")
            return
        
        # Crear figura principal con grid
        fig = plt.figure(figsize=(20, 12))
        gs = GridSpec(3, 4, figure=fig, hspace=0.3, wspace=0.3)
        
        # Título principal
        fig.suptitle('DASHBOARD DE MÉTRICAS DE TESTING - HOTEL RESERVAS', 
                     fontsize=20, fontweight='bold', y=0.98)
        
        # Obtener último registro
        ultimo = self.metricas.datos_historicos.iloc[-1]
        datos = self.metricas.datos_historicos
        
        # Calcular métricas actuales
        cobertura = self.metricas.calcular_cobertura(800, 1000)
        tasa_exito = self.metricas.calcular_tasa_exito(
            int(ultimo['pruebas_exitosas']), 
            int(ultimo['pruebas_ejecutadas'])
        )
        densidad = self.metricas.calcular_densidad_defectos(
            int(ultimo['defectos_encontrados']), 1.0
        )
        indice_calidad = self.metricas.calcular_indice_calidad(
            ultimo['cobertura_codigo'],
            tasa_exito['tasa_exito'],
            densidad['densidad']
        )
        
        # FILA 1: SEMÁFOROS
        ax1 = fig.add_subplot(gs[0, 0])
        self.crear_semaforo(ax1, cobertura['estado'], 'COBERTURA', 
                           f"{cobertura['cobertura_porcentaje']}%")
        
        ax2 = fig.add_subplot(gs[0, 1])
        self.crear_semaforo(ax2, tasa_exito['estado'], 'TASA ÉXITO', 
                           f"{tasa_exito['tasa_exito']}%")
        
        ax3 = fig.add_subplot(gs[0, 2])
        estado_densidad = densidad['estado']
        self.crear_semaforo(ax3, estado_densidad, 'DENSIDAD', 
                           f"{densidad['densidad']:.1f}")
        
        ax4 = fig.add_subplot(gs[0, 3])
        self.crear_semaforo(ax4, indice_calidad['estado'], 'ÍNDICE CALIDAD', 
                           f"{indice_calidad['indice_calidad']}%")
        
        # FILA 2: GRÁFICOS DE TENDENCIA
        ax5 = fig.add_subplot(gs[1, 0:2])
        self.grafico_tendencia_lineal(ax5, datos, 'defectos_encontrados', 
                                      'TENDENCIA DE DEFECTOS', self.colores['ROJO'])
        
        ax6 = fig.add_subplot(gs[1, 2:4])
        self.grafico_tendencia_lineal(ax6, datos, 'cobertura_codigo', 
                                      'TENDENCIA DE COBERTURA', self.colores['AZUL'])
        
        # FILA 3: GRÁFICOS ADICIONALES
        ax7 = fig.add_subplot(gs[2, 0:2])
        self.grafico_barras_apiladas(ax7, datos, 
                                     'DEFECTOS POR SEVERIDAD')
        
        ax8 = fig.add_subplot(gs[2, 2])
        valores_severidad = {
            'Críticos': int(ultimo['defectos_criticos']),
            'Mayores': int(ultimo['defectos_mayores']),
            'Menores': int(ultimo['defectos_menores'])
        }
        self.grafico_pastel(ax8, valores_severidad, 
                           'DISTRIBUCIÓN ACTUAL')
        
        ax9 = fig.add_subplot(gs[2, 3])
        self.grafico_velocimetro(ax9, indice_calidad['indice_calidad'], 
                                'ÍNDICE DE CALIDAD')
        
        # Guardar
        output_path = os.path.join(output_dir, 'dashboard_metricas.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
        print(f"✓ Dashboard generado: {output_path}")
        
        plt.close()
    
    
    def generar_graficos_individuales(self, output_dir: str = './frontend/static'):
        """
        Genera gráficos individuales para uso en web
        """
        os.makedirs(output_dir, exist_ok=True)
        
        if len(self.metricas.datos_historicos) == 0:
            print("⚠ No hay datos históricos")
            return
        
        datos = self.metricas.datos_historicos
        
        # 1. Gráfico de Defectos
        fig, ax = plt.subplots(figsize=(10, 6))
        self.grafico_tendencia_lineal(ax, datos, 'defectos_encontrados', 
                                      'Defectos Encontrados por Día', self.colores['ROJO'])
        plt.savefig(os.path.join(output_dir, 'grafico_defectos.png'), 
                   dpi=100, bbox_inches='tight', facecolor='white')
        plt.close()
        
        # 2. Gráfico de Cobertura
        fig, ax = plt.subplots(figsize=(10, 6))
        self.grafico_tendencia_lineal(ax, datos, 'cobertura_codigo', 
                                      'Cobertura de Código', self.colores['AZUL'])
        plt.savefig(os.path.join(output_dir, 'grafico_cobertura.png'), 
                   dpi=100, bbox_inches='tight', facecolor='white')
        plt.close()
        
        # 3. Gráfico de Severidad
        fig, ax = plt.subplots(figsize=(10, 6))
        self.grafico_barras_apiladas(ax, datos, 'Defectos por Severidad')
        plt.savefig(os.path.join(output_dir, 'grafico_severidad.png'), 
                   dpi=100, bbox_inches='tight', facecolor='white')
        plt.close()
        
        # 4. Semáforos de Estado
        fig, axes = plt.subplots(1, 4, figsize=(16, 4))
        
        ultimo = datos.iloc[-1]
        cobertura = self.metricas.calcular_cobertura(800, 1000)
        tasa_exito = self.metricas.calcular_tasa_exito(
            int(ultimo['pruebas_exitosas']), 
            int(ultimo['pruebas_ejecutadas'])
        )
        densidad = self.metricas.calcular_densidad_defectos(
            int(ultimo['defectos_encontrados']), 1.0
        )
        indice = self.metricas.calcular_indice_calidad(
            ultimo['cobertura_codigo'], tasa_exito['tasa_exito'], densidad['densidad']
        )
        
        self.crear_semaforo(axes[0], cobertura['estado'], 'COBERTURA', 
                           f"{cobertura['cobertura_porcentaje']}%")
        self.crear_semaforo(axes[1], tasa_exito['estado'], 'TASA ÉXITO', 
                           f"{tasa_exito['tasa_exito']}%")
        self.crear_semaforo(axes[2], densidad['estado'], 'DENSIDAD', 
                           f"{densidad['densidad']:.1f}")
        self.crear_semaforo(axes[3], indice['estado'], 'CALIDAD', 
                           f"{indice['indice_calidad']}%")
        
        plt.savefig(os.path.join(output_dir, 'semaforos_estado.png'), 
                   dpi=100, bbox_inches='tight', facecolor='white')
        plt.close()
        
        print(f"✓ Gráficos individuales generados en {output_dir}")
    
    
    def generar_reporte_pdf_style(self, output_dir: str = './frontend/static'):
        """
        Genera un reporte visual estilo informe profesional
        """
        os.makedirs(output_dir, exist_ok=True)
        
        if len(self.metricas.datos_historicos) == 0:
            print("⚠ No hay datos históricos")
            return
        
        fig = plt.figure(figsize=(16, 20))
        gs = GridSpec(6, 2, figure=fig, hspace=0.4, wspace=0.3)
        
        # Encabezado
        fig.text(0.5, 0.98, 'REPORTE DE MÉTRICAS DE TESTING', 
                ha='center', va='top', fontsize=22, fontweight='bold')
        fig.text(0.5, 0.96, f'Sistema de Reservas de Hotel - {datetime.now().strftime("%d/%m/%Y")}', 
                ha='center', va='top', fontsize=14)
        
        datos = self.metricas.datos_historicos
        ultimo = datos.iloc[-1]
        
        # Resumen ejecutivo
        ax_resumen = fig.add_subplot(gs[0, :])
        ax_resumen.axis('off')
        
        criterios = self.metricas.criterios_salida()
        resumen_text = f"""
        RESUMEN EJECUTIVO
        
        Estado del Proyecto: {criterios['estado']}
        Días de Ejecución: {len(datos)}
        Criterios Cumplidos: {criterios['criterios_cumplidos']}/{criterios['criterios_totales']} ({criterios['porcentaje_cumplimiento']:.1f}%)
        
        Total de Pruebas Ejecutadas: {int(ultimo['pruebas_ejecutadas'])}
        Total de Defectos Encontrados: {int(ultimo['defectos_encontrados'])}
        Cobertura de Código: {ultimo['cobertura_codigo']:.1f}%
        """
        
        ax_resumen.text(0.05, 0.5, resumen_text, fontsize=11, 
                       verticalalignment='center', family='monospace',
                       bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))
        
        # Resto de gráficos
        ax1 = fig.add_subplot(gs[1, :])
        self.grafico_tendencia_lineal(ax1, datos, 'defectos_encontrados', 
                                      'Evolución de Defectos', self.colores['ROJO'])
        
        ax2 = fig.add_subplot(gs[2, :])
        self.grafico_barras_apiladas(ax2, datos, 'Defectos por Severidad y Día')
        
        ax3 = fig.add_subplot(gs[3, 0])
        self.grafico_tendencia_lineal(ax3, datos, 'cobertura_codigo', 
                                      'Cobertura de Código', self.colores['AZUL'])
        
        ax4 = fig.add_subplot(gs[3, 1])
        self.grafico_tendencia_lineal(ax4, datos, 'tiempo_ejecucion', 
                                      'Tiempo de Ejecución', self.colores['GRIS'])
        
        # Tabla de criterios
        ax_criterios = fig.add_subplot(gs[4, :])
        ax_criterios.axis('off')
        
        tabla_data = []
        for criterio in criterios['detalles']:
            estado_emoji = '✓' if criterio['cumplido'] else '✗'
            tabla_data.append([
                estado_emoji,
                criterio['nombre'],
                criterio['valor_actual'],
                criterio['valor_requerido']
            ])
        
        table = ax_criterios.table(cellText=tabla_data,
                                  colLabels=['Estado', 'Criterio', 'Actual', 'Requerido'],
                                  cellLoc='left',
                                  loc='center',
                                  colWidths=[0.1, 0.4, 0.25, 0.25])
        
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1, 2)
        
        # Estilizar encabezados
        for i in range(4):
            table[(0, i)].set_facecolor('#3498db')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        # Footer
        fig.text(0.5, 0.02, 'Generado automáticamente por Sistema de Métricas v1.0', 
                ha='center', fontsize=9, style='italic', color='gray')
        
        # Guardar
        output_path = os.path.join(output_dir, 'reporte_completo.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
        print(f"✓ Reporte completo generado: {output_path}")
        
        plt.close()


if __name__ == "__main__":
    print("Dashboard de Métricas - Requiere datos históricos para generar gráficos")
