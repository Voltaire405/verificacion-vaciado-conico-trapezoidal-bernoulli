#!/bin/bash
# Script de instalación con soluciones alternativas para PyBullet

echo "=================================="
echo "Instalación de dependencias"
echo "=================================="

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 no está instalado"
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"
echo "✅ Arquitectura: $(uname -m)"
echo "✅ Sistema: $(uname -s) $(uname -r)"
echo ""

# Intentar instalar PyBullet con diferentes estrategias
echo "Estrategia 1: Intentando instalar última versión de PyBullet..."
if pip install pybullet --upgrade 2>/dev/null; then
    echo "✅ PyBullet instalado exitosamente"
else
    echo "❌ Falló instalación estándar"
    echo ""
    echo "Estrategia 2: Intentando con rueda precompilada..."
    
    # Intentar versiones específicas que tienen wheels para ARM64
    for version in "3.2.5" "3.2.4" "3.2.3" "3.2.2"; do
        echo "  Probando PyBullet $version..."
        if pip install pybullet==$version 2>/dev/null; then
            echo "✅ PyBullet $version instalado exitosamente"
            break
        fi
    done
fi

# Instalar NumPy
echo ""
echo "Instalando NumPy..."
pip install "numpy>=1.24.0"

# Verificar instalación
echo ""
echo "=================================="
echo "Verificando instalación..."
echo "=================================="

python3 << EOF
try:
    import pybullet as p
    print("✅ PyBullet importado correctamente")
    print(f"   Versión: {p.__version__}")
except ImportError as e:
    print(f"❌ Error al importar PyBullet: {e}")
    exit(1)

try:
    import numpy as np
    print("✅ NumPy importado correctamente")
    print(f"   Versión: {np.__version__}")
except ImportError as e:
    print(f"❌ Error al importar NumPy: {e}")
    exit(1)

print("")
print("✅ Todas las dependencias instaladas correctamente")
EOF

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================="
    echo "¡Instalación completada!"
    echo "=================================="
    echo ""
    echo "Para ejecutar la simulación:"
    echo "  python3 main.py"
    echo ""
else
    echo ""
    echo "=================================="
    echo "❌ Hubo problemas con la instalación"
    echo "=================================="
    echo ""
    echo "Soluciones alternativas:"
    echo "1. Instalar Xcode Command Line Tools:"
    echo "   xcode-select --install"
    echo ""
    echo "2. Usar conda en lugar de pip:"
    echo "   conda install -c conda-forge pybullet"
    echo ""
    echo "3. Compilar desde fuente con flags específicos:"
    echo "   CFLAGS='-Wno-error' pip install pybullet --no-binary :all:"
    echo ""
fi

