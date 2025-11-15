#!/bin/bash
# Script para ejecutar la simulación (versión simplificada sin PyBullet)

echo "=================================="
echo "Simulación de Vaciado de Tanques"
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
echo "Ejecutando simulación simplificada (sin PyBullet)..."
echo ""

python3 main_simple.py

