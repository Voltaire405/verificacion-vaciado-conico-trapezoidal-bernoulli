#!/bin/bash
# Script de instalación para la simulación de vaciado de tanques

echo "=================================="
echo "Instalando dependencias..."
echo "=================================="

# Verificar que Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 no está instalado"
    exit 1
fi

echo "Python encontrado: $(python3 --version)"

# Crear entorno virtual (opcional pero recomendado)
echo ""
echo "¿Deseas crear un entorno virtual? (recomendado) [s/N]"
read -r response
if [[ "$response" =~ ^([sS][iI]|[sS])$ ]]; then
    echo "Creando entorno virtual..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Entorno virtual activado"
fi

# Instalar dependencias
echo ""
echo "Instalando paquetes..."
pip install -r requirements.txt

echo ""
echo "=================================="
echo "¡Instalación completada!"
echo "=================================="
echo ""
echo "Para ejecutar la simulación:"
if [[ "$response" =~ ^([sS][iI]|[sS])$ ]]; then
    echo "  1. Activa el entorno virtual: source venv/bin/activate"
    echo "  2. Ejecuta: python main.py"
else
    echo "  python3 main.py"
fi
echo ""

