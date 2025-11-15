"""
Script de prueba para verificar los cálculos físicos.
Ejecutar: python test_physics.py
"""
from physics import TrapezoidalTank, ConicalTank, TorricelliFlow, TankSimulation


def test_tank_geometries():
    """Prueba las geometrías de los tanques."""
    print("=" * 60)
    print("PRUEBA DE GEOMETRÍAS DE TANQUES")
    print("=" * 60)
    
    # Tanque X - Trapezoidal
    tank_x = TrapezoidalTank(1000.0)
    print("\nTanque X (Trapezoidal Invertido):")
    print(f"  Radio superior: {tank_x.radius_top:.3f} m")
    print(f"  Radio inferior: {tank_x.radius_bottom:.3f} m")
    print(f"  Altura: {tank_x.height:.3f} m")
    print(f"  Volumen total: {tank_x.volume_liters:.1f} L")
    
    # Verificar volumen a altura máxima
    vol_at_max = tank_x.get_volume_at_height(tank_x.height)
    print(f"  Volumen a altura máxima: {vol_at_max:.1f} L")
    print(f"  ✅ Correcto" if abs(vol_at_max - 1000.0) < 1.0 else f"  ❌ Error")
    
    # Tanque Y - Cónico
    tank_y = ConicalTank(1000.0)
    print("\nTanque Y (Cónico):")
    print(f"  Radio superior: {tank_y.radius_top:.3f} m")
    print(f"  Radio inferior: {tank_y.radius_bottom:.3f} m")
    print(f"  Altura: {tank_y.height:.3f} m")
    print(f"  Volumen total: {tank_y.volume_liters:.1f} L")
    
    # Verificar volumen a altura máxima
    vol_at_max = tank_y.get_volume_at_height(tank_y.height)
    print(f"  Volumen a altura máxima: {vol_at_max:.1f} L")
    print(f"  ✅ Correcto" if abs(vol_at_max - 1000.0) < 1.0 else f"  ❌ Error")
    
    # Comparar alturas
    print("\n" + "=" * 60)
    print("COMPARACIÓN DE ALTURAS")
    print("=" * 60)
    print(f"Tanque X: {tank_x.height:.3f} m")
    print(f"Tanque Y: {tank_y.height:.3f} m")
    print(f"Diferencia: {abs(tank_x.height - tank_y.height):.3f} m")


def test_torricelli():
    """Prueba la ecuación de Torricelli."""
    print("\n" + "=" * 60)
    print("PRUEBA DE ECUACIÓN DE TORRICELLI")
    print("=" * 60)
    
    flow = TorricelliFlow(outlet_radius=0.015)
    
    print(f"\nRadio del orificio: {flow.outlet_radius*1000:.1f} mm")
    print(f"Área del orificio: {flow.outlet_area*10000:.2f} cm²")
    print(f"Coeficiente de descarga: {flow.discharge_coefficient}")
    
    # Probar a diferentes alturas
    heights = [0.5, 1.0, 1.5, 2.0]
    print("\nVelocidad y caudal a diferentes alturas:")
    print("-" * 60)
    print(f"{'Altura (m)':<12} {'Velocidad (m/s)':<18} {'Caudal (L/s)':<15}")
    print("-" * 60)
    
    for h in heights:
        v = flow.get_outlet_velocity(h)
        q = flow.get_flow_rate_liters_per_second(h)
        print(f"{h:<12.1f} {v:<18.3f} {q:<15.3f}")


def test_simulation():
    """Prueba la simulación de vaciado."""
    print("\n" + "=" * 60)
    print("PRUEBA DE SIMULACIÓN DE VACIADO")
    print("=" * 60)
    
    # Crear tanques
    tank_x = TrapezoidalTank(1000.0)
    tank_y = ConicalTank(1000.0)
    flow = TorricelliFlow(outlet_radius=0.015)
    
    # Crear simulaciones
    sim_x = TankSimulation(tank_x, flow)
    sim_y = TankSimulation(tank_y, flow)
    
    print("\nSimulando primeros 10 segundos...")
    print("-" * 60)
    print(f"{'Tiempo (s)':<12} {'Vol X (L)':<15} {'Vol Y (L)':<15} {'Dif (L)':<12}")
    print("-" * 60)
    
    dt = 0.1  # 100 ms
    for i in range(100):  # 10 segundos
        vol_x, _ = sim_x.update(dt)
        vol_y, _ = sim_y.update(dt)
        
        if i % 10 == 0:  # Mostrar cada segundo
            diff = vol_x - vol_y
            print(f"{sim_x.time_elapsed:<12.1f} {vol_x:<15.1f} {vol_y:<15.1f} {diff:<12.1f}")
    
    print("\n" + "=" * 60)
    print("ANÁLISIS INICIAL")
    print("=" * 60)
    
    if sim_x.current_volume > sim_y.current_volume:
        print("✅ Tanque Y se está vaciando más rápido")
        print("   (tiene menos volumen después de 10s)")
    elif sim_y.current_volume > sim_x.current_volume:
        print("✅ Tanque X se está vaciando más rápido")
        print("   (tiene menos volumen después de 10s)")
    else:
        print("⚖️  Ambos tanques se vacían al mismo ritmo")
    
    print(f"\nVolumen perdido en 10s:")
    print(f"  Tanque X: {1000.0 - sim_x.current_volume:.1f} L")
    print(f"  Tanque Y: {1000.0 - sim_y.current_volume:.1f} L")


def test_volume_height_conversion():
    """Prueba la conversión entre volumen y altura."""
    print("\n" + "=" * 60)
    print("PRUEBA DE CONVERSIÓN VOLUMEN ↔ ALTURA")
    print("=" * 60)
    
    tank_x = TrapezoidalTank(1000.0)
    tank_y = ConicalTank(1000.0)
    
    volumes = [0, 250, 500, 750, 1000]
    
    print("\nTanque X (Trapezoidal):")
    print("-" * 40)
    print(f"{'Volumen (L)':<15} {'Altura (m)':<15}")
    print("-" * 40)
    for vol in volumes:
        h = tank_x.get_height_from_volume(vol)
        print(f"{vol:<15.0f} {h:<15.3f}")
    
    print("\nTanque Y (Cónico):")
    print("-" * 40)
    print(f"{'Volumen (L)':<15} {'Altura (m)':<15}")
    print("-" * 40)
    for vol in volumes:
        h = tank_y.get_height_from_volume(vol)
        print(f"{vol:<15.0f} {h:<15.3f}")


def main():
    """Ejecuta todas las pruebas."""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "PRUEBAS DE FÍSICA - VACIADO DE TANQUES" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    test_tank_geometries()
    test_torricelli()
    test_volume_height_conversion()
    test_simulation()
    
    print("\n" + "=" * 60)
    print("PRUEBAS COMPLETADAS")
    print("=" * 60)
    print("\nPara ver la simulación completa, ejecuta:")
    print("  python main.py")
    print()


if __name__ == "__main__":
    main()

