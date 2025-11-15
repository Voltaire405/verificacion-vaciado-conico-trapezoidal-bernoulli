"""
Simulador usando PyBullet para física realista de vaciado de tanques.
"""
import pybullet as p
import pybullet_data
import numpy as np
from typing import List, Tuple, Dict
from physics import TrapezoidalTank, ConicalTank, TorricelliFlow, TankSimulation


class WaterParticle:
    """Representa una partícula de agua en la simulación."""
    
    def __init__(self, body_id: int, position: Tuple[float, float, float]):
        self.body_id = body_id
        self.position = position
        self.lifetime = 0.0
        
    def update_position(self):
        """Actualiza la posición de la partícula desde PyBullet."""
        pos, _ = p.getBasePositionAndOrientation(self.body_id)
        self.position = pos


class TankSimulator:
    """
    Simulador principal usando PyBullet para física realista.
    """
    
    def __init__(self, use_gui: bool = False):
        """
        Args:
            use_gui: Si True, muestra la ventana 3D de PyBullet (para debug)
        """
        # Inicializar PyBullet
        if use_gui:
            self.physics_client = p.connect(p.GUI)
        else:
            self.physics_client = p.connect(p.DIRECT)
            
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setGravity(0, 0, -9.81)
        
        # Crear geometrías de tanques
        self.tank_x = TrapezoidalTank(1000.0)
        self.tank_y = ConicalTank(1000.0)
        
        # Crear simuladores de flujo
        self.flow = TorricelliFlow(outlet_radius=0.015)
        self.sim_x = TankSimulation(self.tank_x, self.flow)
        self.sim_y = TankSimulation(self.tank_y, self.flow)
        
        # Partículas de agua
        self.particles_x: List[WaterParticle] = []
        self.particles_y: List[WaterParticle] = []
        
        # IDs de cuerpos de tanques en PyBullet
        self.tank_x_body = None
        self.tank_y_body = None
        
        # Configuración de partículas
        self.particle_radius = 0.02  # 2 cm
        self.max_particles_per_tank = 200
        self.particle_spawn_timer_x = 0.0
        self.particle_spawn_timer_y = 0.0
        self.particle_spawn_interval = 0.1  # segundos
        
        # Estado de la simulación
        self.time_step = 1.0 / 240.0  # 240 Hz
        self.simulation_time = 0.0
        self.is_running = False
        self.winner = None  # 'X' o 'Y'
        
        # Crear entorno
        self._setup_environment()
        
    def _setup_environment(self):
        """Configura el entorno de PyBullet."""
        # Crear plano base
        p.createCollisionShape(p.GEOM_PLANE)
        p.createMultiBody(0, 0)
        
        # Crear visualización de tanques (solo colisiones, no visual complejo)
        # Tanque X - posición izquierda
        self._create_tank_x_collision(-1.5, 0, 0)
        
        # Tanque Y - posición derecha
        self._create_tank_y_collision(1.5, 0, 0)
        
    def _create_tank_x_collision(self, x: float, y: float, z: float):
        """Crea geometría de colisión para tanque X (trapezoidal)."""
        # Crear múltiples cilindros apilados para aproximar la forma trapezoidal
        num_segments = 10
        segment_height = self.tank_x.height / num_segments
        
        for i in range(num_segments):
            h = i * segment_height
            r = self.tank_x.radius_bottom + (self.tank_x.radius_top - self.tank_x.radius_bottom) * (h / self.tank_x.height)
            
            collision_shape = p.createCollisionShape(
                p.GEOM_CYLINDER,
                radius=r,
                height=segment_height
            )
            
            p.createMultiBody(
                baseMass=0,
                baseCollisionShapeIndex=collision_shape,
                basePosition=[x, y, z + h + segment_height/2]
            )
            
    def _create_tank_y_collision(self, x: float, y: float, z: float):
        """Crea geometría de colisión para tanque Y (cónico)."""
        # Crear múltiples cilindros apilados para aproximar la forma cónica
        num_segments = 10
        segment_height = self.tank_y.height / num_segments
        
        for i in range(num_segments):
            h = i * segment_height
            r = self.tank_y.radius_bottom + (self.tank_y.radius_top - self.tank_y.radius_bottom) * (h / self.tank_y.height)
            
            collision_shape = p.createCollisionShape(
                p.GEOM_CYLINDER,
                radius=r,
                height=segment_height
            )
            
            p.createMultiBody(
                baseMass=0,
                baseCollisionShapeIndex=collision_shape,
                basePosition=[x, y, z + h + segment_height/2]
            )
            
    def _create_water_particle(self, x: float, y: float, z: float) -> int:
        """
        Crea una partícula de agua en PyBullet.
        
        Returns:
            ID del cuerpo creado
        """
        collision_shape = p.createCollisionShape(
            p.GEOM_SPHERE,
            radius=self.particle_radius
        )
        
        visual_shape = p.createVisualShape(
            p.GEOM_SPHERE,
            radius=self.particle_radius,
            rgbaColor=[0.2, 0.6, 0.8, 1.0]
        )
        
        body_id = p.createMultiBody(
            baseMass=0.001,  # 1 gramo
            baseCollisionShapeIndex=collision_shape,
            baseVisualShapeIndex=visual_shape,
            basePosition=[x, y, z]
        )
        
        # Configurar propiedades de fricción y restitución
        p.changeDynamics(
            body_id,
            -1,
            lateralFriction=0.1,
            restitution=0.3
        )
        
        return body_id
        
    def _spawn_particles_for_tank(self, tank_x_pos: float, tank_height: float, 
                                   particles_list: List[WaterParticle], 
                                   flow_rate: float) -> None:
        """Genera partículas de agua saliendo del tanque."""
        if len(particles_list) >= self.max_particles_per_tank:
            return
            
        if flow_rate <= 0:
            return
            
        # Posición de salida (grifo en la base)
        outlet_x = tank_x_pos
        outlet_y = 0.0
        outlet_z = 0.05  # Ligeramente sobre el suelo
        
        # Crear partícula
        body_id = self._create_water_particle(outlet_x, outlet_y, outlet_z)
        
        # Aplicar velocidad inicial basada en Torricelli
        velocity = self.flow.get_outlet_velocity(tank_height)
        p.resetBaseVelocity(
            body_id,
            linearVelocity=[0, 0, -velocity * 0.5]  # Hacia abajo
        )
        
        particle = WaterParticle(body_id, (outlet_x, outlet_y, outlet_z))
        particles_list.append(particle)
        
    def _cleanup_particles(self, particles_list: List[WaterParticle], max_lifetime: float = 5.0):
        """Elimina partículas viejas o que han caído muy bajo."""
        to_remove = []
        
        for particle in particles_list:
            particle.update_position()
            particle.lifetime += self.time_step
            
            # Eliminar si está muy abajo o muy vieja
            if particle.position[2] < -0.5 or particle.lifetime > max_lifetime:
                to_remove.append(particle)
                
        for particle in to_remove:
            p.removeBody(particle.body_id)
            particles_list.remove(particle)
            
    def reset(self):
        """Reinicia la simulación."""
        # Limpiar todas las partículas
        for particle in self.particles_x + self.particles_y:
            p.removeBody(particle.body_id)
            
        self.particles_x.clear()
        self.particles_y.clear()
        
        # Reiniciar simulaciones
        self.sim_x.reset()
        self.sim_y.reset()
        
        # Reiniciar timers
        self.particle_spawn_timer_x = 0.0
        self.particle_spawn_timer_y = 0.0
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
        
        # Actualizar timers de spawn de partículas
        self.particle_spawn_timer_x += self.time_step
        self.particle_spawn_timer_y += self.time_step
        
        # Generar partículas si es necesario
        if self.particle_spawn_timer_x >= self.particle_spawn_interval and not self.sim_x.is_empty():
            flow_rate_x = self.flow.get_flow_rate_liters_per_second(height_x)
            self._spawn_particles_for_tank(-1.5, height_x, self.particles_x, flow_rate_x)
            self.particle_spawn_timer_x = 0.0
            
        if self.particle_spawn_timer_y >= self.particle_spawn_interval and not self.sim_y.is_empty():
            flow_rate_y = self.flow.get_flow_rate_liters_per_second(height_y)
            self._spawn_particles_for_tank(1.5, height_y, self.particles_y, flow_rate_y)
            self.particle_spawn_timer_y = 0.0
            
        # Limpiar partículas viejas
        self._cleanup_particles(self.particles_x)
        self._cleanup_particles(self.particles_y)
        
        # Paso de simulación de PyBullet
        p.stepSimulation()
        
        # Actualizar tiempo
        self.simulation_time += self.time_step
        
        # Verificar ganador
        if self.winner is None:
            if self.sim_x.is_empty() and not self.sim_y.is_empty():
                self.winner = 'X'
            elif self.sim_y.is_empty() and not self.sim_x.is_empty():
                self.winner = 'Y'
            elif self.sim_x.is_empty() and self.sim_y.is_empty():
                # Empate (muy improbable)
                self.winner = 'Empate'
                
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
                'particle_count': len(self.particles_x)
            },
            'tank_y': {
                'volume': self.sim_y.current_volume,
                'height': height_y,
                'max_height': self.tank_y.height,
                'is_empty': self.sim_y.is_empty(),
                'particle_count': len(self.particles_y)
            },
            'winner': self.winner,
            'is_running': self.is_running
        }
        
    def cleanup(self):
        """Limpia recursos de PyBullet."""
        p.disconnect()

