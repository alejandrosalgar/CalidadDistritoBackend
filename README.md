# Backend - Análisis de Calidad de Datos

Este backend proporciona endpoints para analizar la calidad de datos de los archivos Excel `Cartera.xlsx` y `Recaudo.xlsx`.

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar el servidor:
```bash
python app.py
```

El servidor se ejecutará en `http://localhost:5000`

## Endpoints Disponibles

### 1. Análisis de Calidad - Cartera
- **URL**: `GET /api/calidad-cartera`
- **Descripción**: Analiza la calidad de datos del archivo `Cartera.xlsx`
- **Columnas analizadas**: TCC, Renta, Desc. Edad, N° Ctas Contrato, Valor Cartera, Fecha Corte

### 2. Análisis de Calidad - Recaudo
- **URL**: `GET /api/calidad-recaudo`
- **Descripción**: Analiza la calidad de datos del archivo `Recaudo.xlsx`
- **Columnas analizadas**: Renta, N° Transacciones, N° Contribuyentes, N° Ctas Contrato, Recaudo, Mes, Año

### 3. Análisis Completo
- **URL**: `GET /api/calidad-todos`
- **Descripción**: Analiza la calidad de ambos datasets y proporciona un resumen general

### 4. Health Check
- **URL**: `GET /api/health`
- **Descripción**: Verifica el estado del servidor

## Análisis de Calidad

El sistema realiza los siguientes análisis por columna:

### Para Cartera.xlsx:
- **TCC**: Verifica códigos alfanuméricos
- **Renta**: Verifica valores numéricos positivos
- **Desc. Edad**: Verifica descripciones de edad válidas
- **N° Ctas Contrato**: Verifica números enteros positivos
- **Valor Cartera**: Verifica valores monetarios positivos
- **Fecha Corte**: Verifica fechas válidas

### Para Recaudo.xlsx:
- **Renta**: Verifica valores numéricos positivos
- **N° Transacciones**: Verifica números enteros positivos
- **N° Contribuyentes**: Verifica números enteros positivos
- **N° Ctas Contrato**: Verifica números enteros positivos
- **Recaudo**: Verifica valores monetarios positivos
- **Mes**: Verifica meses válidos (1-12 o nombres)
- **Año**: Verifica años válidos (1900-2100)

## Respuesta de los Endpoints

Cada endpoint devuelve un JSON con:
- `dataset`: Nombre del dataset analizado
- `total_registros`: Número total de registros
- `columnas_analizadas`: Lista de columnas analizadas
- `porcentaje_confianza`: Porcentaje de confianza general del dataset
- `analisis_columnas`: Análisis detallado por columna
- `fecha_analisis`: Timestamp del análisis

## Ejemplo de Respuesta

```json
{
  "dataset": "Cartera",
  "total_registros": 1000,
  "columnas_analizadas": ["TCC", "Renta", "Desc. Edad", "N° Ctas Contrato", "Valor Cartera", "Fecha Corte"],
  "porcentaje_confianza": 85.5,
  "analisis_columnas": {
    "TCC": {
      "valores_nulos": 0,
      "porcentaje_nulos": 0.0,
      "valores_unicos": 50,
      "analisis_especifico": {
        "tipo_esperado": "Código alfanumérico",
        "valores_validos": 1000,
        "porcentaje_validez": 100.0
      }
    }
  },
  "fecha_analisis": "2024-01-15T10:30:00"
}
``` 