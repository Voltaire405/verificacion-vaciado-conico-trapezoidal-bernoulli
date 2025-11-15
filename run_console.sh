#!/bin/bash
# Script para ejecutar la simulación en consola (sin Tkinter)

echo "=================================="
echo "Simulación de Vaciado de Tanques"
echo "Versión Consola"
echo "=================================="
echo ""

# Verificar si NumPy está instalado
if python3 -c "import numpy" 2>/dev/null; then
    echo "✅ NumPy instalado"
else
    echo "⚠️  NumPy no encontrado, instalando..."
    pip install numpy
fi

echo ""
echo "Ejecutando simulación en consola..."
echo ""

python3 main_console.py

