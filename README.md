# Simulación de Vaciado de Tanques

Simulación física realista del vaciado de dos tanques de diferentes geometrías usando PyBullet para física y Tkinter para visualización.

## Descripción del Problema

¿Cuál tanque se vacía primero?

- **Tanque X**: Forma trapezoidal invertida (ancho arriba, estrecho abajo)
- **Tanque Y**: Forma cónica (estrecho arriba, ancho abajo)

Ambos tanques tienen:
- Capacidad: 1000 litros
- Mismo orificio de salida en la base
- Mismas condiciones iniciales

## Física Implementada

### Ecuación de Torricelli
La velocidad de salida del agua se calcula usando:

```
v = √(2gh)
```

Donde:
- `v` = velocidad de salida (m/s)
- `g` = aceleración de la gravedad (9.81 m/s²)
- `h` = altura del agua sobre el orificio (m)

### Caudal de Salida
```
Q = Cd × A × v
```

Donde:
- `Q` = caudal (m³/s)
- `Cd` = coeficiente de descarga (0.6)
- `A` = área del orificio
- `v` = velocidad de Torricelli

## Características

- ✅ Ecuación de Torricelli para flujo de salida (v = √(2gh))
- ✅ Cálculos físicos precisos sin dependencias complejas
- ✅ Visualización 2D de ambos tanques en tiempo real
- ✅ Gráfico comparativo de volumen vs tiempo
- ✅ Controles de inicio/pausa/reinicio
- ✅ Detección automática del ganador
- ✅ Funciona en cualquier sistema (Windows, macOS, Linux)

## Requisitos

### Versión Simplificada (Recomendada)
- Python 3.8+
- NumPy >= 1.24.0
- Tkinter (incluido en Python)

### Versión Completa (Opcional)
- Todo lo anterior +
- PyBullet >= 3.2.5 (requiere compilación C++)

## Dependencias

### NumPy

La simulación utiliza NumPy para:
- Cálculos numéricos de la ecuación de Torricelli
- Geometría de tanques (tronco de cono)
- Integración temporal del vaciado
- Búsqueda binaria para inversión de funciones (altura ↔ volumen)

**Versiones compatibles**: NumPy 1.24.0 - 2.2.6+

```bash
# Ver versión instalada
python3 -c "import numpy; print(numpy.__version__)"
```

**Estado actual en el proyecto**: NumPy 2.2.6 ✅

### PyBullet (Opcional)

Solo requerido para visualización 3D de partículas. La física funciona identicamente sin PyBullet.

**Nota**: PyBullet requiere compilación C++ y puede fallar en macOS Sequoia + Apple Silicon.

## Instalación

### ⚡ Instalación Rápida (Recomendada - Sin PyBullet)

```bash
# Actualizar pip a la última versión
pip install --upgrade pip

# Instalar NumPy
pip install numpy
```

Si deseas una versión específica de NumPy:

```bash
# Última versión (recomendada)
pip install "numpy>=2.0.0"

# Versión estable compatible con Python 3.8-3.9
pip install "numpy>=1.24.0,<2.0.0"

# O especificar versión exacta
pip install numpy==2.2.6
```

### 🔬 Instalación Completa (Con PyBullet - Opcional)

**Nota**: PyBullet requiere compilación C++ y puede fallar en macOS Sequoia + Apple Silicon.

```bash
pip install --upgrade pip
pip install "numpy>=1.24.0" "pybullet>=3.2.5"
```

Si encuentras errores de compilación, consulta [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## Verificación de Dependencias

Después de instalar, verifica que todo funciona correctamente:

```bash
# Verificar NumPy
python3 -c "import numpy as np; print(f'NumPy {np.__version__} ✅')"

# Verificar que el módulo de física funciona
python3 -c "from physics import TrapezoidalTank, ConicalTank; print('Physics module ✅')"

# Ejecutar prueba rápida
python3 test_physics.py
```

### Compatibilidad de Versiones

| NumPy | Python | Estado | Notas |
|-------|--------|--------|-------|
| 1.24.0 - 1.26.x | 3.8, 3.9, 3.10, 3.11 | ✅ Estable | Versión LTS |
| 2.0.0 - 2.2.6 | 3.9, 3.10, 3.11, 3.12 | ✅ Actual | Última (recomendada) |
| < 1.24.0 | Cualquiera | ❌ No soportado | Falta soporte de tipos |
| > 2.2.6 | 3.9+ | ✅ Probable | Versiones futuras |

## Uso

### 🖥️ Versión Consola (Recomendada - Funciona Siempre)

```bash
./run_console.sh
# O directamente:
python3 main_console.py
```

Muestra la simulación en la terminal con ASCII art. **No requiere interfaz gráfica**.

### 🎨 Versión con Interfaz Gráfica (Requiere Tkinter)

```bash
./run.sh
# O directamente:
python3 main_simple.py
```

Ventana con visualización 2D y gráficos. Requiere Tkinter instalado.

### 🔬 Versión Completa (Con PyBullet - Opcional)

```bash
python3 main.py
```

Solo si PyBullet se instaló correctamente.

### Controles

- **▶ INICIAR**: Comienza la simulación
- **⏸ PAUSAR**: Pausa la simulación
- **↻ REINICIAR**: Reinicia la simulación desde el inicio

## Estructura del Proyecto

```
vaciado-volumenes/
├── 📄 Aplicación Principal
│   ├── main.py                  # App con PyBullet + Tkinter
│   ├── main_simple.py           # App con Tkinter (sin PyBullet)
│   └── main_console.py          # App en consola (sin interfaz gráfica)
│
├── 🔧 Motores de Simulación
│   ├── simulator.py             # Simulador con PyBullet 3D
│   └── simulator_simple.py      # Simulador matemático (NumPy)
│
├── 📊 Física y Visualización
│   ├── physics.py               # Ecuaciones: Torricelli, geometrías
│   └── visualizer.py            # Interfaz Tkinter 2D
│
├── 📋 Configuración
│   ├── requirements.txt         # Dependencias (PyBullet + NumPy)
│   ├── requirements_simple.txt  # Dependencias (solo NumPy)
│   ├── .gitignore               # Archivos ignorados en Git
│
├── 🚀 Ejecución
│   ├── run.sh                   # Script: versión gráfica
│   ├── run_console.sh           # Script: versión consola
│   ├── install.sh               # Script: instalación manual
│   └── install_fix.sh           # Script: instalación con fallbacks
│
├── 🧪 Pruebas y Validación
│   └── test_physics.py          # Tests de las ecuaciones físicas
│
└── 📚 Documentación
    ├── README.md                # Este archivo
    ├── INICIO_RAPIDO.md         # Guía de inicio rápido
    ├── SOLUCION.md              # Soluciones a problemas
    ├── TROUBLESHOOTING.md       # Guía de problemas
    ├── VERIFICACION.md          # Checklist de implementación
    └── ARQUITECTURA.md          # Detalles de diseño (si aplica)
```

## Descripción de Archivos

### 🔬 Módulo de Física

**`physics.py`** (271 líneas)
- `TankGeometry`: Clase base para geometrías
- `TrapezoidalTank`: Tanque trapezoidal invertido (X)
- `ConicalTank`: Tanque cónico (Y)
- `TorricelliFlow`: Ecuación de Torricelli v = √(2gh)
- `TankSimulation`: Integración temporal del vaciado

Implementa:
- Volumen de tronco de cono: V = (πh/3)(R² + Rr + r²)
- Velocidad de Torricelli: v = √(2gh)
- Caudal con descarga: Q = Cd × A × v
- Inversión altura ↔ volumen mediante búsqueda binaria

### 🎮 Motores de Simulación

**`simulator.py`** (331 líneas)
- Integración con PyBullet para física 3D
- Simulación de partículas de agua
- Colisiones y gravedad realista
- Detección automática de ganador

**`simulator_simple.py`** (108 líneas)
- Versión sin PyBullet (solo NumPy)
- Implementa la misma física usando cálculos matemáticos
- **Alternativa ligera y portable**

### 🖼️ Visualización

**`visualizer.py`** (461 líneas)
- Interfaz Tkinter con tema oscuro
- Visualización 2D de tanques
- Gráfico comparativo volumen vs tiempo
- Controles: Iniciar/Pausar/Reiniciar
- Indicadores de volumen, altura, tiempo

### 📱 Aplicaciones

**`main.py`** (115 líneas) - PyBullet + Tkinter
- Aplicación completa con todas las características
- Requiere: NumPy + PyBullet + Tkinter

**`main_simple.py`** (115 líneas) - Tkinter solo
- Simulación matemática con interfaz gráfica
- Requiere: NumPy + Tkinter
- Alternativa a main.py (sin PyBullet)

**`main_console.py`** (215 líneas) - Consola
- Simulación en terminal con ASCII art
- Requiere: solo NumPy
- **Funciona en cualquier sistema**

### 🧪 Pruebas

**`test_physics.py`** (215 líneas)
- Pruebas de geometrías de tanques
- Verificación de ecuación de Torricelli
- Tests de conversión volumen ↔ altura
- Simulación de primeros segundos

## Resultado Esperado

La simulación mostrará visualmente cuál tanque se vacía primero. El resultado depende de:

1. **Geometría del tanque**: Afecta cómo cambia la altura del agua con el volumen
2. **Presión hidrostática**: Mayor altura = mayor velocidad de salida
3. **Área de la sección transversal**: Determina qué tan rápido baja el nivel

**Predicción teórica**: El tanque cónico (Y) debería vaciarse más rápido porque mantiene mayor altura de agua (y por tanto mayor presión) durante más tiempo del vaciado.

## Notas Técnicas

### Dependencias

- **NumPy**: Librería fundamental para cálculos numéricos
  - Usada para: √, π, búsqueda binaria, interpolación
  - Versión mínima: 1.24.0 (soporte de tipos)
  - Versión actual: 2.2.6 (optimizaciones y mejoras)
  - Sin NumPy: imposible ejecutar (requerida)

- **PyBullet**: Motor de física 3D (opcional)
  - Usada para: simulación de colisiones, partículas
  - Versión mínima: 3.2.2
  - Estado: problemas en macOS Sequoia + ARM64
  - Sin PyBullet: la simulación funciona igual (sin visualización 3D)

### Arquitectura

- La simulación usa **integración numérica explícita** (Euler hacia adelante)
- Paso de tiempo: 1/240 segundos para estabilidad
- Se ejecutan 4 pasos de simulación por frame de visualización (60 FPS)
- Precisión de búsqueda binaria: 0.0001 m (convergencia rápida)

### Ecuaciones Implementadas

La simulación resuelve numéricamente:

```
dV/dt = -Cd × A_orificio × √(2g × h(V))
```

Donde:
- `h(V)` se calcula invirtiendo la función `V(h)` geométrica
- La integración acumula `ΔV = Q(h) × Δt` en cada paso

### Optimizaciones

- Búsqueda binaria para conversión altura ↔ volumen (O(log n))
- Cálculo lazy de la altura (solo cuando cambia volumen)
- Límite de vacío: 0.1 L para evitar divisiones por cero

## Compatibilidad de Sistemas

| Sistema | Python | NumPy | Estado |
|---------|--------|-------|--------|
| Windows 10+ | 3.8-3.12 | 1.24-2.2 | ✅ Soportado |
| macOS Intel | 3.8-3.12 | 1.24-2.2 | ✅ Soportado |
| macOS Sequoia (ARM64) | 3.10+ | 2.0+ | ✅ Soportado (sin PyBullet) |
| Linux (x86_64) | 3.8-3.12 | 1.24-2.2 | ✅ Soportado |
| Linux (ARM64) | 3.10+ | 2.0+ | ✅ Soportado (sin PyBullet) |

## Autor

Simulación creada para demostrar principios de hidrodinámica y la ecuación de Torricelli.

