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
- NumPy
- Tkinter (incluido en Python)

### Versión Completa (Opcional)
- Todo lo anterior +
- PyBullet (requiere compilación C++)

## Instalación

### ⚡ Instalación Rápida (Recomendada - Sin PyBullet)

```bash
pip install numpy
```

### 🔬 Instalación Completa (Con PyBullet - Opcional)

**Nota**: PyBullet requiere compilación C++ y puede fallar en macOS Sequoia + Apple Silicon.

```bash
pip install pybullet numpy
```

Si encuentras errores, consulta [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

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
├── main.py           # Aplicación principal
├── simulator.py      # Simulador con PyBullet
├── visualizer.py     # Interfaz gráfica con Tkinter
├── physics.py        # Cálculos físicos y geometrías
├── requirements.txt  # Dependencias
└── README.md         # Este archivo
```

## Archivos

### `physics.py`
- Clases de geometría para tanques (trapezoidal y cónico)
- Implementación de la ecuación de Torricelli
- Cálculos de volumen y altura
- Simulación del vaciado

### `simulator.py`
- Integración con PyBullet
- Simulación de partículas de agua
- Física de colisiones
- Gestión del estado de los tanques

### `visualizer.py`
- Interfaz gráfica con Tkinter
- Visualización 2D de tanques
- Gráfico de volumen vs tiempo
- Controles de usuario

### `main.py`
- Punto de entrada de la aplicación
- Coordinación entre simulador y visualizador
- Loop principal de actualización

## Resultado Esperado

La simulación mostrará visualmente cuál tanque se vacía primero. El resultado depende de:

1. **Geometría del tanque**: Afecta cómo cambia la altura del agua con el volumen
2. **Presión hidrostática**: Mayor altura = mayor velocidad de salida
3. **Área de la sección transversal**: Determina qué tan rápido baja el nivel

**Predicción teórica**: El tanque cónico (Y) debería vaciarse más rápido porque mantiene mayor altura de agua (y por tanto mayor presión) durante más tiempo del vaciado.

## Notas Técnicas

- La simulación usa PyBullet en modo DIRECT (sin GUI 3D) para mejor rendimiento
- Las partículas de agua son aproximaciones visuales del flujo
- El paso de tiempo es de 1/240 segundos para estabilidad numérica
- Se ejecutan 4 pasos de simulación por frame de visualización

## Autor

Simulación creada para demostrar principios de hidrodinámica y la ecuación de Torricelli.

