#!/usr/bin/env python3
"""
Script para ejecutar el backend Flask de calidad de datos
"""

import subprocess
import sys
import os
import time
from pathlib import Path

def run_backend():
    """Ejecuta el backend Flask"""
    print("🚀 Iniciando backend Flask...")
    
    try:
        # Verificar que estamos en el directorio correcto
        current_dir = Path.cwd()
        if not (current_dir / "app.py").exists():
            print("❌ Error: No se encontró app.py en el directorio actual")
            print(f"   Directorio actual: {current_dir}")
            return False
        
        # Verificar que los archivos Excel estén en el directorio padre
        parent_dir = current_dir.parent
        cartera_file = parent_dir / "Cartera.xlsx"
        recaudo_file = parent_dir / "Recaudo.xlsx"
        
        if not cartera_file.exists():
            print(f"❌ Error: No se encontró Cartera.xlsx en {parent_dir}")
            return False
            
        if not recaudo_file.exists():
            print(f"❌ Error: No se encontró Recaudo.xlsx en {parent_dir}")
            return False
        
        print("✅ Archivos Excel encontrados")
        
        # Instalar dependencias si no están instaladas
        print("📦 Verificando dependencias...")
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                         check=True, capture_output=True)
            print("✅ Dependencias instaladas correctamente")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error instalando dependencias: {e}")
            return False
        
        # Ejecutar el servidor Flask
        print("🌐 Iniciando servidor en http://localhost:5000")
        print("📊 Endpoints disponibles:")
        print("   - GET /api/calidad-cartera")
        print("   - GET /api/calidad-recaudo") 
        print("   - GET /api/calidad-todos")
        print("   - GET /api/health")
        print("\n⏹️  Presiona Ctrl+C para detener el servidor")
        
        # Ejecutar Flask
        subprocess.run([sys.executable, "app.py"])
        
    except KeyboardInterrupt:
        print("\n🛑 Servidor detenido por el usuario")
    except Exception as e:
        print(f"❌ Error ejecutando el servidor: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = run_backend()
    if not success:
        sys.exit(1) 