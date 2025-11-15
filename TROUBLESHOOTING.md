# Guía de Resolución de Problemas

## Problema 1: Error al instalar PyBullet en macOS

### Síntoma
```
error: command '/usr/bin/clang' failed with exit code 1
ERROR: Failed building wheel for pybullet
```

### Causa
PyBullet necesita compilarse desde fuente en macOS Sequoia (25.x) con Apple Silicon, y puede haber incompatibilidades con Clang 17.

### ✅ Solución
Usa la **versión simplificada** que no requiere PyBullet:
```bash
python3 main_simple.py
# O versión de consola:
python3 main_console.py
```

---

## Problema 2: Error "No module named '_tkinter'"

### Síntoma
```
ModuleNotFoundError: No module named '_tkinter'
```

### Causa
Python instalado con Homebrew no incluye Tkinter por defecto.

### ✅ Solución
Usa la **versión de consola**:
```bash
./run_console.sh
# O directamente:
python3 main_console.py
```

Esta versión muestra la simulación en la terminal con ASCII art.

---

## Soluciones (en orden de preferencia)

### ✅ Solución 1: Usar script de instalación automático

```bash
./install_fix.sh
```

Este script intenta múltiples estrategias automáticamente.

---

### ✅ Solución 2: Instalar última versión de PyBullet

```bash
pip install --upgrade pip
pip install pybullet --upgrade
pip install numpy
```

Las versiones más recientes de PyBullet tienen mejor soporte para Apple Silicon.

---

### ✅ Solución 3: Instalar Xcode Command Line Tools

Si falta el compilador o headers:

```bash
xcode-select --install
```

Luego reintentar:
```bash
pip install -r requirements.txt
```

---

### ✅ Solución 4: Usar Conda (alternativa a pip)

Conda tiene binarios precompilados:

```bash
# Instalar conda si no lo tienes
# https://docs.conda.io/en/latest/miniconda.html

conda create -n tank_sim python=3.10
conda activate tank_sim
conda install -c conda-forge pybullet numpy
```

---

### ✅ Solución 5: Compilar con flags permisivos

Si las warnings causan el fallo:

```bash
CFLAGS='-Wno-error' pip install pybullet --no-binary :all:
```

---

### ✅ Solución 6: Usar versión específica con wheel

Probar versiones que tienen ruedas precompiladas:

```bash
pip install pybullet==3.2.5
# O si falla, probar:
pip install pybullet==3.2.4
pip install pybullet==3.2.3
```

---

## Verificar Instalación

Después de instalar, verifica que funcione:

```bash
python3 -c "import pybullet as p; print(f'PyBullet {p.__version__} OK')"
```

---

## Alternativa: Simulación sin PyBullet 3D

Si PyBullet no se puede instalar, la simulación puede funcionar sin física 3D completa usando solo los cálculos matemáticos:

### Crear versión simplificada:

```bash
# Editar simulator.py para usar modo simplificado
python3 main.py --no-pybullet  # (requiere modificación)
```

La ecuación de Torricelli y los cálculos de vaciado funcionan independientemente de PyBullet. PyBullet solo añade visualización 3D de partículas.

---

## Información del Sistema

Para reportar problemas, incluye:

```bash
python3 --version
uname -a
clang --version
pip --version
```

---

## Contacto y Soporte

Si ninguna solución funciona:

1. Verifica que tienes la última versión de macOS actualizada
2. Actualiza Xcode desde App Store
3. Considera usar una máquina virtual con Linux
4. Usa Docker con imagen de Python preconfigurada

---

## Notas Técnicas

- **PyBullet** es una biblioteca de física 3D que requiere compilación C++
- En **Apple Silicon (M1/M2/M3)** puede haber problemas de compatibilidad
- **macOS Sequoia** es muy reciente y algunas bibliotecas aún no tienen soporte completo
- Las **ruedas precompiladas** (wheels) evitan la compilación pero no siempre están disponibles

---

## Solución Rápida para Demostración

Si solo quieres ver la simulación funcionando rápidamente:

```bash
# Usar Python 3.9 o 3.10 (mejor compatibilidad)
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install pybullet numpy

# Si falla, usar conda:
conda create -n demo python=3.10
conda activate demo
conda install -c conda-forge pybullet numpy tkinter
python main.py
```

