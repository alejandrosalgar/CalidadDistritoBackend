from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from datetime import datetime
import os
import re

app = Flask(__name__)
CORS(app)

def analizar_calidad_cartera():
    """
    Analiza la calidad de datos del archivo Cartera.xlsx
    Columnas: TCC, Renta, Desc. Edad, N° Ctas Contrato, Valor Cartera, Fecha Corte
    """
    try:
        df = pd.read_excel('../Cartera.xlsx')
        
        # Análisis básico
        total_registros = len(df)
        columnas = df.columns.tolist()
        
        # Análisis por columna
        analisis_columnas = {}
        
        for columna in columnas:
            col_data = df[columna]
            
            # Valores nulos
            valores_nulos = int(col_data.isnull().sum())
            porcentaje_nulos = (valores_nulos / total_registros) * 100
            
            # Valores únicos
            valores_unicos = int(col_data.nunique())
            
            # Análisis específico por tipo de columna
            analisis_especifico = {}
            
            if 'TCC' in columna:
                # Verificar si son códigos alfanuméricos
                patron_tcc = r'^[A-Z0-9]+$'
                valores_validos = int(col_data.astype(str).str.match(patron_tcc).sum())
                porcentaje_validez = (valores_validos / total_registros) * 100
                analisis_especifico = {
                    'tipo_esperado': 'Código alfanumérico',
                    'valores_validos': valores_validos,
                    'porcentaje_validez': round(porcentaje_validez, 2)
                }
                
            elif 'Renta' in columna:
                # Verificar si son valores numéricos
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Valor numérico positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'Desc. Edad' in columna:
                # Verificar si son descripciones de edad
                patron_edad = r'^(Joven|Adulto|Mayor|.*años?.*)$'
                valores_validos = int(col_data.astype(str).str.match(patron_edad, case=False).sum())
                porcentaje_validez = (valores_validos / total_registros) * 100
                analisis_especifico = {
                    'tipo_esperado': 'Descripción de edad',
                    'valores_validos': valores_validos,
                    'porcentaje_validez': round(porcentaje_validez, 2)
                }
                
            elif 'N° Ctas Contrato' in columna:
                # Verificar si son números enteros positivos
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_enteros = int((pd.to_numeric(col_data, errors='coerce') % 1 == 0).sum())
                    porcentaje_enteros = (valores_enteros / valores_numericos) * 100
                else:
                    porcentaje_enteros = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Número entero positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_enteros': round(porcentaje_enteros, 2)
                }
                
            elif 'Valor Cartera' in columna:
                # Verificar si son valores monetarios
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    valores_positivos = 0
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Valor monetario positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'Fecha Corte' in columna:
                # Verificar si son fechas válidas
                fechas_validas = int(pd.to_datetime(col_data, errors='coerce').notna().sum())
                porcentaje_fechas_validas = (fechas_validas / total_registros) * 100
                analisis_especifico = {
                    'tipo_esperado': 'Fecha válida',
                    'fechas_validas': fechas_validas,
                    'porcentaje_fechas_validas': round(porcentaje_fechas_validas, 2)
                }
            
            analisis_columnas[columna] = {
                'valores_nulos': int(valores_nulos),
                'porcentaje_nulos': round(porcentaje_nulos, 2),
                'valores_unicos': int(valores_unicos),
                'analisis_especifico': analisis_especifico
            }
        
        # Calcular porcentaje de confianza general
        porcentajes_validez = []
        for col_analisis in analisis_columnas.values():
            if 'porcentaje_validez' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_validez'])
            elif 'porcentaje_numericos' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_numericos'])
            elif 'porcentaje_fechas_validas' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_fechas_validas'])
        
        porcentaje_confianza = np.mean(porcentajes_validez) if porcentajes_validez else 0
        
        return {
            'dataset': 'Cartera',
            'total_registros': total_registros,
            'columnas_analizadas': columnas,
            'porcentaje_confianza': round(porcentaje_confianza, 2),
            'analisis_columnas': analisis_columnas,
            'fecha_analisis': datetime.now().isoformat()
        }
        
    except Exception as e:
        return {
            'error': f'Error analizando Cartera.xlsx: {str(e)}',
            'dataset': 'Cartera'
        }

def analizar_calidad_recaudo():
    """
    Analiza la calidad de datos del archivo Recaudo.xlsx
    Columnas: Renta, N° Transacciones, N° Contribuyentes, N° Ctas Contrato, Recaudo, Mes, Año
    """
    try:
        df = pd.read_excel('../Recaudo.xlsx')
        
        # Análisis básico
        total_registros = len(df)
        columnas = df.columns.tolist()
        
        # Análisis por columna
        analisis_columnas = {}
        
        for columna in columnas:
            col_data = df[columna]
            
            # Valores nulos
            valores_nulos = int(col_data.isnull().sum())
            porcentaje_nulos = (valores_nulos / total_registros) * 100
            
            # Valores únicos
            valores_unicos = int(col_data.nunique())
            
            # Análisis específico por tipo de columna
            analisis_especifico = {}
            
            if 'Renta' in columna:
                # Verificar si son valores numéricos
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    valores_positivos = 0
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Valor numérico positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'N° Transacciones' in columna:
                # Verificar si son números enteros positivos
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_enteros = int((pd.to_numeric(col_data, errors='coerce') % 1 == 0).sum())
                    porcentaje_enteros = (valores_enteros / valores_numericos) * 100
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    porcentaje_enteros = 0
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Número entero positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_enteros': round(porcentaje_enteros, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'N° Contribuyentes' in columna:
                # Verificar si son números enteros positivos
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_enteros = int((pd.to_numeric(col_data, errors='coerce') % 1 == 0).sum())
                    porcentaje_enteros = (valores_enteros / valores_numericos) * 100
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    porcentaje_enteros = 0
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Número entero positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_enteros': round(porcentaje_enteros, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'N° Ctas Contrato' in columna:
                # Verificar si son números enteros positivos
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_enteros = int((pd.to_numeric(col_data, errors='coerce') % 1 == 0).sum())
                    porcentaje_enteros = (valores_enteros / valores_numericos) * 100
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    porcentaje_enteros = 0
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Número entero positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_enteros': round(porcentaje_enteros, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'Recaudo' in columna:
                # Verificar si son valores monetarios
                valores_numericos = int(pd.to_numeric(col_data, errors='coerce').notna().sum())
                porcentaje_numericos = (valores_numericos / total_registros) * 100
                if porcentaje_numericos > 0:
                    valores_positivos = int((pd.to_numeric(col_data, errors='coerce') > 0).sum())
                    porcentaje_positivos = (valores_positivos / valores_numericos) * 100
                else:
                    valores_positivos = 0
                    porcentaje_positivos = 0
                    
                analisis_especifico = {
                    'tipo_esperado': 'Valor monetario positivo',
                    'valores_numericos': valores_numericos,
                    'porcentaje_numericos': round(porcentaje_numericos, 2),
                    'porcentaje_positivos': round(porcentaje_positivos, 2)
                }
                
            elif 'Mes' in columna:
                # Verificar si son meses válidos (1-12 o nombres de meses)
                meses_numericos = pd.to_numeric(col_data, errors='coerce')
                meses_validos_num = int(((meses_numericos >= 1) & (meses_numericos <= 12)).sum())
                
                # Verificar nombres de meses
                nombres_meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
                               'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
                patron_meses = '|'.join(nombres_meses)
                meses_validos_nombre = int(col_data.astype(str).str.lower().str.match(patron_meses).sum())
                
                total_meses_validos = meses_validos_num + meses_validos_nombre
                porcentaje_meses_validos = (total_meses_validos / total_registros) * 100
                
                analisis_especifico = {
                    'tipo_esperado': 'Mes válido (1-12 o nombre)',
                    'meses_validos': total_meses_validos,
                    'porcentaje_meses_validos': round(porcentaje_meses_validos, 2)
                }
                
            elif 'Año' in columna:
                # Verificar si son años válidos (4 dígitos, entre 1900 y 2100)
                años_numericos = pd.to_numeric(col_data, errors='coerce')
                años_validos = int(((años_numericos >= 1900) & (años_numericos <= 2100)).sum())
                porcentaje_años_validos = (años_validos / total_registros) * 100
                
                analisis_especifico = {
                    'tipo_esperado': 'Año válido (1900-2100)',
                    'años_validos': años_validos,
                    'porcentaje_años_validos': round(porcentaje_años_validos, 2)
                }
            
            analisis_columnas[columna] = {
                'valores_nulos': int(valores_nulos),
                'porcentaje_nulos': round(porcentaje_nulos, 2),
                'valores_unicos': int(valores_unicos),
                'analisis_especifico': analisis_especifico
            }
        
        # Calcular porcentaje de confianza general
        porcentajes_validez = []
        for col_analisis in analisis_columnas.values():
            if 'porcentaje_validez' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_validez'])
            elif 'porcentaje_numericos' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_numericos'])
            elif 'porcentaje_meses_validos' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_meses_validos'])
            elif 'porcentaje_años_validos' in col_analisis['analisis_especifico']:
                porcentajes_validez.append(col_analisis['analisis_especifico']['porcentaje_años_validos'])
        
        porcentaje_confianza = np.mean(porcentajes_validez) if porcentajes_validez else 0
        
        return {
            'dataset': 'Recaudo',
            'total_registros': total_registros,
            'columnas_analizadas': columnas,
            'porcentaje_confianza': round(porcentaje_confianza, 2),
            'analisis_columnas': analisis_columnas,
            'fecha_analisis': datetime.now().isoformat()
        }
        
    except Exception as e:
        return {
            'error': f'Error analizando Recaudo.xlsx: {str(e)}',
            'dataset': 'Recaudo'
        }

@app.route('/api/calidad-cartera', methods=['GET'])
def endpoint_calidad_cartera():
    """Endpoint para analizar la calidad de datos de Cartera.xlsx"""
    return jsonify(analizar_calidad_cartera())

@app.route('/api/calidad-recaudo', methods=['GET'])
def endpoint_calidad_recaudo():
    """Endpoint para analizar la calidad de datos de Recaudo.xlsx"""
    return jsonify(analizar_calidad_recaudo())

@app.route('/api/calidad-todos', methods=['GET'])
def endpoint_calidad_todos():
    """Endpoint para analizar la calidad de ambos datasets"""
    cartera = analizar_calidad_cartera()
    recaudo = analizar_calidad_recaudo()
    
    return jsonify({
        'cartera': cartera,
        'recaudo': recaudo,
        'resumen': {
            'total_datasets': 2,
            'promedio_confianza': round((cartera.get('porcentaje_confianza', 0) + recaudo.get('porcentaje_confianza', 0)) / 2, 2),
            'fecha_analisis': datetime.now().isoformat()
        }
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Endpoint de salud del servidor"""
    return jsonify({
        'status': 'OK',
        'message': 'Backend de calidad de datos funcionando correctamente',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("🚀 Iniciando servidor de calidad de datos...")
    print("📊 Endpoints disponibles:")
    print("   - GET /api/calidad-cartera")
    print("   - GET /api/calidad-recaudo") 
    print("   - GET /api/calidad-todos")
    print("   - GET /api/health")
    app.run(debug=True, host='0.0.0.0', port=5000) 