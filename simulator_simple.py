"""
Simulador simplificado SIN PyBullet.
Usa solo cálculos matemáticos de la ecuación de Torricelli.
Funciona en cualquier sistema sin dependencias de compilación.
"""
import numpy as np
from typing import Dict
from physics import TrapezoidalTank, ConicalTank, TorricelliFlow, TankSimulation


class SimpleTankSimulator:
    """
    Simulador sin PyBullet - solo matemáticas puras.
    Mantiene toda la funcionalidad de cálculo físico.
    """
    
    def __init__(self, use_gui: bool = False):
        """
        Args:
            use_gui: Ignorado en esta versión (compatibilidad con API original)
        """
        # Crear geometrías de tanques
        self.tank_x = TrapezoidalTank(1000.0)
        self.tank_y = ConicalTank(1000.0)
        
        # Crear simuladores de flujo
        self.flow = TorricelliFlow(outlet_radius=0.015)
        self.sim_x = TankSimulation(self.tank_x, self.flow)
        self.sim_y = TankSimulation(self.tank_y, self.flow)
        
        # Estado de la simulación
        self.time_step = 1.0 / 240.0  # 240 Hz
        self.simulation_time = 0.0
        self.is_running = False
        self.winner = None
        
        print("⚠️  Modo simplificado (sin PyBullet)")
        print("    Usando solo cálculos matemáticos de Torricelli")
        
    def reset(self):
        """Reinicia la simulación."""
        self.sim_x.reset()
        self.sim_y.reset()
        self.simulation_time = 0.0
        self.winner = None
        
    def start(self):
        """Inicia la simulación."""
        self.is_running = True
        
    def pause(self):
        """Pausa la simulación."""
        self.is_running = False
        
    def step(self) -> Dict:
        """
        Ejecuta un paso de simulación.
        
        Returns:
            Diccionario con estado actual de ambos tanques
        """
        if not self.is_running:
            return self.get_state()
            
        # Actualizar simulaciones de física del agua
        vol_x, height_x = self.sim_x.update(self.time_step)
        vol_y, height_y = self.sim_y.update(self.time_step)
        
        # Actualizar tiempo
        self.simulation_time += self.time_step
        
        # Verificar ganador
        if self.winner is None:
            if self.sim_x.is_empty() and not self.sim_y.is_empty():
                self.winner = 'X'
                print(f"\n🏆 ¡TANQUE X SE VACIÓ PRIMERO! (t = {self.simulation_time:.1f}s)")
            elif self.sim_y.is_empty() and not self.sim_x.is_empty():
                self.winner = 'Y'
                print(f"\n🏆 ¡TANQUE Y SE VACIÓ PRIMERO! (t = {self.simulation_time:.1f}s)")
            elif self.sim_x.is_empty() and self.sim_y.is_empty():
                self.winner = 'Empate'
                print(f"\n🏆 ¡EMPATE! Ambos se vaciaron al mismo tiempo")
                
        return self.get_state()
        
    def get_state(self) -> Dict:
        """
        Obtiene el estado actual de la simulación.
        
        Returns:
            Diccionario con información de estado
        """
        height_x = self.tank_x.get_height_from_volume(self.sim_x.current_volume)
        height_y = self.tank_y.get_height_from_volume(self.sim_y.current_volume)
        
        return {
            'time': self.simulation_time,
            'tank_x': {
                'volume': self.sim_x.current_volume,
                'height': height_x,
                'max_height': self.tank_x.height,
                'is_empty': self.sim_x.is_empty(),
                'particle_count': 0  # No hay partículas en modo simple
            },
            'tank_y': {
                'volume': self.sim_y.current_volume,
                'height': height_y,
                'max_height': self.tank_y.height,
                'is_empty': self.sim_y.is_empty(),
                'particle_count': 0
            },
            'winner': self.winner,
            'is_running': self.is_running
        }
        
    def cleanup(self):
        """Limpia recursos (no hace nada en versión simple)."""
        pass

