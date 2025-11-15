"""
Aplicación principal SIN PyBullet.
Versión simplificada que funciona sin dependencias de compilación.
"""
import sys
from simulator_simple import SimpleTankSimulator
from visualizer import TankVisualizer


class TankSimulationApp:
    """
    Aplicación principal que coordina el simulador y el visualizador.
    Versión simplificada sin PyBullet.
    """
    
    def __init__(self):
        # Crear simulador simplificado
        self.simulator = SimpleTankSimulator(use_gui=False)
        
        # Crear visualizador
        self.visualizer = TankVisualizer(
            on_start_callback=self.on_start,
            on_pause_callback=self.on_pause,
            on_reset_callback=self.on_reset
        )
        
        # Estado
        self.is_running = False
        self.update_interval = 16  # ~60 FPS (16 ms)
        
    def on_start(self):
        """Callback cuando se presiona el botón Start."""
        self.simulator.start()
        self.is_running = True
        self._schedule_update()
        
    def on_pause(self):
        """Callback cuando se presiona el botón Pause."""
        self.simulator.pause()
        self.is_running = False
        
    def on_reset(self):
        """Callback cuando se presiona el botón Reset."""
        self.simulator.reset()
        self.is_running = False
        
        # Actualizar visualización con estado inicial
        state = self.simulator.get_state()
        self.visualizer.update(state)
        
    def _schedule_update(self):
        """Programa la próxima actualización."""
        if self.is_running:
            self.update()
            self.visualizer.get_root().after(self.update_interval, self._schedule_update)
            
    def update(self):
        """Actualiza la simulación y la visualización."""
        # Ejecutar múltiples pasos de simulación por frame para acelerar
        steps_per_frame = 4
        for _ in range(steps_per_frame):
            state = self.simulator.step()
            
        # Actualizar visualización
        self.visualizer.update(state)
        
        # Detener si ambos tanques están vacíos
        if state['tank_x']['is_empty'] and state['tank_y']['is_empty']:
            self.is_running = False
            self.simulator.pause()
            
    def run(self):
        """Inicia la aplicación."""
        print("=" * 60)
        print("SIMULACIÓN DE VACIADO DE TANQUES")
        print("Versión Simplificada (sin PyBullet)")
        print("=" * 60)
        print("\n⚠️  NOTA: Esta versión usa solo cálculos matemáticos")
        print("   No requiere PyBullet ni compilación C++")
        print("   La física es idéntica, solo sin visualización 3D")
        print("\nConfiguración:")
        print(f"  - Tanque X: Trapezoidal invertido (1000 L)")
        print(f"    * Radio superior: {self.simulator.tank_x.radius_top:.2f} m")
        print(f"    * Radio inferior: {self.simulator.tank_x.radius_bottom:.2f} m")
        print(f"    * Altura: {self.simulator.tank_x.height:.2f} m")
        print(f"\n  - Tanque Y: Cónico (1000 L)")
        print(f"    * Radio superior: {self.simulator.tank_y.radius_top:.2f} m")
        print(f"    * Radio inferior: {self.simulator.tank_y.radius_bottom:.2f} m")
        print(f"    * Altura: {self.simulator.tank_y.height:.2f} m")
        print(f"\n  - Orificio de salida: {self.simulator.flow.outlet_radius*1000:.1f} mm")
        print(f"  - Coeficiente de descarga: {self.simulator.flow.discharge_coefficient}")
        print(f"  - Ecuación: v = √(2gh) (Torricelli)")
        print("\n" + "=" * 60)
        print("Presiona 'INICIAR' para comenzar la simulación")
        print("=" * 60 + "\n")
        
        # Inicializar visualización con estado inicial
        state = self.simulator.get_state()
        self.visualizer.update(state)
        
        # Iniciar loop de Tkinter
        try:
            self.visualizer.run()
        except KeyboardInterrupt:
            print("\nSimulación interrumpida por el usuario")
        finally:
            self.cleanup()
            
    def cleanup(self):
        """Limpia recursos."""
        print("\nLimpiando recursos...")
        self.simulator.cleanup()
        print("¡Simulación finalizada!")


def main():
    """Punto de entrada principal."""
    try:
        app = TankSimulationApp()
        app.run()
    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

