"""
Aplicación de consola - funciona sin Tkinter.
Muestra la simulación en la terminal con actualizaciones en tiempo real.
"""
import sys
import time
import os
from simulator_simple import SimpleTankSimulator


def clear_screen():
    """Limpia la pantalla de la terminal."""
    os.system('clear' if os.name != 'nt' else 'cls')


def draw_tank(volume_percent, width=40, height=15, name="Tank"):
    """Dibuja un tanque en ASCII art."""
    lines = []
    lines.append(f"╔{'═' * width}╗")
    
    filled_height = int(height * volume_percent)
    
    for i in range(height):
        if i < height - filled_height:
            lines.append(f"║{' ' * width}║")
        else:
            lines.append(f"║{'█' * width}║")
    
    lines.append(f"╚{'═' * width}╝")
    lines.append(f"   {name}")
    
    return lines


def print_side_by_side(tank_x_lines, tank_y_lines):
    """Imprime dos tanques lado a lado."""
    for line_x, line_y in zip(tank_x_lines, tank_y_lines):
        print(f"{line_x}    {line_y}")


def format_time(seconds):
    """Formatea el tiempo en mm:ss."""
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"


def run_simulation():
    """Ejecuta la simulación en la consola."""
    print("\n" + "=" * 80)
    print("SIMULACIÓN DE VACIADO DE TANQUES".center(80))
    print("Versión Consola (sin interfaz gráfica)".center(80))
    print("=" * 80)
    
    # Crear simulador
    simulator = SimpleTankSimulator(use_gui=False)
    
    print("\nConfiguración:")
    print(f"  Tanque X (Trapezoidal): {simulator.tank_x.height:.2f}m altura")
    print(f"  Tanque Y (Cónico):      {simulator.tank_y.height:.2f}m altura")
    print(f"  Orificio de salida:     {simulator.flow.outlet_radius*1000:.1f}mm")
    print(f"  Ecuación: v = √(2gh)")
    print("\nPresiona ENTER para iniciar...")
    input()
    
    # Iniciar simulación
    simulator.start()
    
    update_interval = 0.05  # 50ms entre actualizaciones
    last_update = time.time()
    
    try:
        while not (simulator.sim_x.is_empty() and simulator.sim_y.is_empty()):
            current_time = time.time()
            
            if current_time - last_update >= update_interval:
                # Ejecutar pasos de simulación
                for _ in range(10):
                    state = simulator.step()
                
                # Limpiar pantalla
                clear_screen()
                
                # Encabezado
                print("\n" + "=" * 80)
                print(f"TIEMPO: {format_time(state['time'])}".center(80))
                print("=" * 80 + "\n")
                
                # Calcular porcentajes
                vol_x_percent = state['tank_x']['volume'] / 1000.0
                vol_y_percent = state['tank_y']['volume'] / 1000.0
                
                # Dibujar tanques
                tank_x_art = draw_tank(vol_x_percent, width=30, height=12, 
                                       name="TANQUE X (Trapezoidal)")
                tank_y_art = draw_tank(vol_y_percent, width=30, height=12, 
                                       name="TANQUE Y (Cónico)")
                
                print_side_by_side(tank_x_art, tank_y_art)
                
                # Información numérica
                print("\n" + "-" * 80)
                print(f"TANQUE X: {state['tank_x']['volume']:7.1f} L  |  "
                      f"Altura: {state['tank_x']['height']:.3f} m  |  "
                      f"{'VACÍO' if state['tank_x']['is_empty'] else 'Vaciando...'}")
                print(f"TANQUE Y: {state['tank_y']['volume']:7.1f} L  |  "
                      f"Altura: {state['tank_y']['height']:.3f} m  |  "
                      f"{'VACÍO' if state['tank_y']['is_empty'] else 'Vaciando...'}")
                print("-" * 80)
                
                # Barra de progreso
                progress_x = int(40 * (1 - vol_x_percent))
                progress_y = int(40 * (1 - vol_y_percent))
                
                print(f"\nProgreso X: [{'█' * progress_x}{'░' * (40 - progress_x)}] "
                      f"{(1-vol_x_percent)*100:.1f}%")
                print(f"Progreso Y: [{'█' * progress_y}{'░' * (40 - progress_y)}] "
                      f"{(1-vol_y_percent)*100:.1f}%")
                
                # Ganador
                if state['winner']:
                    print("\n" + "=" * 80)
                    if state['winner'] == 'X':
                        print("🏆 ¡TANQUE X SE VACIÓ PRIMERO!".center(80))
                    elif state['winner'] == 'Y':
                        print("🏆 ¡TANQUE Y SE VACIÓ PRIMERO!".center(80))
                    else:
                        print("🏆 ¡EMPATE!".center(80))
                    print("=" * 80)
                
                print("\nPresiona Ctrl+C para salir")
                
                last_update = current_time
            
            time.sleep(0.01)
    
    except KeyboardInterrupt:
        print("\n\n" + "=" * 80)
        print("Simulación interrumpida por el usuario".center(80))
        print("=" * 80)
    
    finally:
        simulator.cleanup()
        
        # Resumen final
        state = simulator.get_state()
        print("\n" + "=" * 80)
        print("RESUMEN FINAL".center(80))
        print("=" * 80)
        print(f"\nTiempo total: {format_time(state['time'])}")
        print(f"Volumen final X: {state['tank_x']['volume']:.1f} L")
        print(f"Volumen final Y: {state['tank_y']['volume']:.1f} L")
        
        if state['winner']:
            print(f"\n🏆 Ganador: TANQUE {state['winner']}")
        
        print("\n" + "=" * 80)
        print("¡Gracias por usar la simulación!".center(80))
        print("=" * 80 + "\n")


def main():
    """Punto de entrada principal."""
    try:
        run_simulation()
    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

