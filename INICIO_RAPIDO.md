# 🚀 Inicio Rápido

## ✅ Solución Lista para Usar

Tu sistema tiene **dos problemas**:
1. ❌ PyBullet no compila (macOS Sequoia + ARM64)
2. ❌ Tkinter no disponible (Python de Homebrew)

**Solución**: Usa la **versión de consola** que funciona sin dependencias gráficas.

---

## 📋 Pasos para Ejecutar

### 1. Instalar NumPy (si no está instalado)

```bash
pip install numpy
```

### 2. Ejecutar la simulación

```bash
cd /Users/voltaire405/development/fisica/vaciado-volumenes
./run_console.sh
```

O directamente:

```bash
python3 main_console.py
```

### 3. Usar la simulación

1. Verás la configuración de los tanques
2. Presiona **ENTER** para iniciar
3. Observa los tanques vaciándose en tiempo real (ASCII art)
4. Presiona **Ctrl+C** para salir en cualquier momento

---

## 🎬 Ejemplo de Salida

```
================================================================================
                        TIEMPO: 00:45                        
================================================================================

╔══════════════════════════════╗    ╔══════════════════════════════╗
║                              ║    ║                              ║
║                              ║    ║                              ║
║                              ║    ║                              ║
║                              ║    ║                              ║
║                              ║    ║                              ║
║                              ║    ║                              ║
║██████████████████████████████║    ║                              ║
║██████████████████████████████║    ║                              ║
║██████████████████████████████║    ║██████████████████████████████║
║██████████████████████████████║    ║██████████████████████████████║
║██████████████████████████████║    ║██████████████████████████████║
║██████████████████████████████║    ║██████████████████████████████║
╚══════════════════════════════╝    ╚══════════════════════════════╝
   TANQUE X (Trapezoidal)              TANQUE Y (Cónico)

--------------------------------------------------------------------------------
TANQUE X:   450.3 L  |  Altura: 0.845 m  |  Vaciando...
TANQUE Y:   320.7 L  |  Altura: 0.623 m  |  Vaciando...
--------------------------------------------------------------------------------

Progreso X: [████████████████░░░░░░░░░░░░░░░░░░░░░░░░] 54.9%
Progreso Y: [███████████████████████░░░░░░░░░░░░░░░░░] 67.9%
```

---

## 📊 ¿Qué Verás?

1. **Tanques en ASCII**: Representación visual del nivel de agua
2. **Información numérica**: Volumen y altura exactos
3. **Barras de progreso**: Porcentaje vaciado
4. **Tiempo transcurrido**: En formato mm:ss
5. **Ganador**: Cuando un tanque se vacíe primero

---

## 🎯 Resultado Esperado

La simulación mostrará que el **Tanque Y (cónico)** se vacía primero porque:
- Mantiene mayor altura de agua durante más tiempo
- Mayor altura = mayor presión hidrostática
- Mayor presión = mayor velocidad de salida (Torricelli)
- Mayor velocidad = mayor caudal

---

## 🔧 Versiones Disponibles

| Versión | Comando | Requisitos | Estado |
|---------|---------|------------|--------|
| **Consola** | `python3 main_console.py` | Solo NumPy | ✅ Funciona |
| Gráfica Simple | `python3 main_simple.py` | NumPy + Tkinter | ❌ Falta Tkinter |
| Completa | `python3 main.py` | NumPy + PyBullet + Tkinter | ❌ PyBullet no compila |

**Recomendación**: Usa la versión de **consola**.

---

## 🧪 Verificar que Funciona

Prueba rápida:

```bash
python3 -c "
from simulator_simple import SimpleTankSimulator
sim = SimpleTankSimulator()
sim.start()
state = sim.step()
print(f'✅ OK - Tanque X: {state[\"tank_x\"][\"volume\"]:.0f}L')
"
```

Si ves "✅ OK", todo está listo!

---

## 💡 Consejos

- La simulación es en **tiempo real** (puede tardar varios minutos)
- Puedes pausar con **Ctrl+Z** y reanudar con `fg`
- Para salir en cualquier momento: **Ctrl+C**
- Los cálculos son **exactos** (ecuación de Torricelli)

---

## 📚 Más Información

- **README.md**: Documentación completa
- **SOLUCION.md**: Explicación de los problemas resueltos
- **TROUBLESHOOTING.md**: Guía de problemas comunes
- **test_physics.py**: Pruebas de los cálculos físicos

---

## 🎉 ¡Listo!

Ejecuta ahora:

```bash
./run_console.sh
```

Y disfruta de la simulación! 🚀

