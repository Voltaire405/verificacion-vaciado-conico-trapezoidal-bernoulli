"""
Módulo de física para simulación de vaciado de tanques.
Implementa la ecuación de Torricelli y cálculos geométricos.
"""
import numpy as np
from typing import Tuple


class TankGeometry:
    """Clase base para geometría de tanques."""
    
    def __init__(self, volume_liters: float):
        self.volume_liters = volume_liters
        self.volume_m3 = volume_liters / 1000.0  # Convertir a m³
        
    def get_volume_at_height(self, h: float) -> float:
        """Retorna el volumen en litros a una altura h en metros."""
        raise NotImplementedError
        
    def get_height_from_volume(self, volume_liters: float) -> float:
        """Retorna la altura en metros dado un volumen en litros."""
        raise NotImplementedError
        
    def get_cross_section_area(self, h: float) -> float:
        """Retorna el área de la sección transversal a altura h."""
        raise NotImplementedError


class TrapezoidalTank(TankGeometry):
    """
    Tanque trapezoidal invertido (Tank X).
    Base superior ancha, base inferior estrecha.
    """
    
    def __init__(self, volume_liters: float = 1000.0):
        super().__init__(volume_liters)
        # Parámetros del tanque trapezoidal
        self.radius_top = 0.6  # Radio superior (m)
        self.radius_bottom = 0.2  # Radio inferior (m)
        # Calcular altura necesaria para el volumen
        self.height = self._calculate_height()
        
    def _calculate_height(self) -> float:
        """Calcula la altura necesaria para el volumen especificado."""
        # Volumen de un tronco de cono: V = (π*h/3)(R² + R*r + r²)
        R = self.radius_top
        r = self.radius_bottom
        V = self.volume_m3
        h = (3 * V) / (np.pi * (R**2 + R*r + r**2))
        return h
        
    def get_volume_at_height(self, h: float) -> float:
        """Volumen en litros desde el fondo hasta altura h."""
        if h <= 0:
            return 0.0
        if h >= self.height:
            return self.volume_liters
            
        # Radio a altura h (interpolación lineal)
        r_h = self.radius_bottom + (self.radius_top - self.radius_bottom) * (h / self.height)
        
        # Volumen del tronco de cono desde 0 hasta h
        V = (np.pi * h / 3) * (self.radius_bottom**2 + self.radius_bottom * r_h + r_h**2)
        return V * 1000.0  # Convertir a litros
        
    def get_height_from_volume(self, volume_liters: float) -> float:
        """Altura correspondiente a un volumen dado."""
        if volume_liters <= 0:
            return 0.0
        if volume_liters >= self.volume_liters:
            return self.height
            
        # Búsqueda binaria para encontrar la altura
        h_min, h_max = 0.0, self.height
        while h_max - h_min > 0.0001:
            h_mid = (h_min + h_max) / 2
            v_mid = self.get_volume_at_height(h_mid)
            if v_mid < volume_liters:
                h_min = h_mid
            else:
                h_max = h_mid
        return (h_min + h_max) / 2
        
    def get_cross_section_area(self, h: float) -> float:
        """Área de la sección transversal a altura h."""
        if h <= 0:
            return np.pi * self.radius_bottom**2
        if h >= self.height:
            return np.pi * self.radius_top**2
            
        r_h = self.radius_bottom + (self.radius_top - self.radius_bottom) * (h / self.height)
        return np.pi * r_h**2


class ConicalTank(TankGeometry):
    """
    Tanque cónico (Tank Y).
    Base inferior ancha, base superior estrecha.
    """
    
    def __init__(self, volume_liters: float = 1000.0):
        super().__init__(volume_liters)
        # Parámetros del tanque cónico
        self.radius_bottom = 0.6  # Radio inferior (m)
        self.radius_top = 0.2  # Radio superior (m)
        # Calcular altura necesaria para el volumen
        self.height = self._calculate_height()
        
    def _calculate_height(self) -> float:
        """Calcula la altura necesaria para el volumen especificado."""
        # Volumen de un tronco de cono: V = (π*h/3)(R² + R*r + r²)
        R = self.radius_bottom
        r = self.radius_top
        V = self.volume_m3
        h = (3 * V) / (np.pi * (R**2 + R*r + r**2))
        return h
        
    def get_volume_at_height(self, h: float) -> float:
        """Volumen en litros desde el fondo hasta altura h."""
        if h <= 0:
            return 0.0
        if h >= self.height:
            return self.volume_liters
            
        # Radio a altura h (interpolación lineal)
        r_h = self.radius_bottom + (self.radius_top - self.radius_bottom) * (h / self.height)
        
        # Volumen del tronco de cono desde 0 hasta h
        V = (np.pi * h / 3) * (self.radius_bottom**2 + self.radius_bottom * r_h + r_h**2)
        return V * 1000.0  # Convertir a litros
        
    def get_height_from_volume(self, volume_liters: float) -> float:
        """Altura correspondiente a un volumen dado."""
        if volume_liters <= 0:
            return 0.0
        if volume_liters >= self.volume_liters:
            return self.height
            
        # Búsqueda binaria para encontrar la altura
        h_min, h_max = 0.0, self.height
        while h_max - h_min > 0.0001:
            h_mid = (h_min + h_max) / 2
            v_mid = self.get_volume_at_height(h_mid)
            if v_mid < volume_liters:
                h_min = h_mid
            else:
                h_max = h_mid
        return (h_min + h_max) / 2
        
    def get_cross_section_area(self, h: float) -> float:
        """Área de la sección transversal a altura h."""
        if h <= 0:
            return np.pi * self.radius_bottom**2
        if h >= self.height:
            return np.pi * self.radius_top**2
            
        r_h = self.radius_bottom + (self.radius_top - self.radius_bottom) * (h / self.height)
        return np.pi * r_h**2


class TorricelliFlow:
    """
    Implementa la ecuación de Torricelli para flujo de salida.
    v = √(2gh)
    """
    
    def __init__(self, outlet_radius: float = 0.015, gravity: float = 9.81):
        """
        Args:
            outlet_radius: Radio del orificio de salida en metros (1.5 cm por defecto)
            gravity: Aceleración de la gravedad en m/s²
        """
        self.outlet_radius = outlet_radius
        self.outlet_area = np.pi * outlet_radius**2
        self.gravity = gravity
        self.discharge_coefficient = 0.6  # Coeficiente de descarga típico
        
    def get_outlet_velocity(self, height: float) -> float:
        """
        Calcula la velocidad de salida según Torricelli.
        
        Args:
            height: Altura del agua sobre el orificio en metros
            
        Returns:
            Velocidad de salida en m/s
        """
        if height <= 0:
            return 0.0
        return np.sqrt(2 * self.gravity * height)
        
    def get_flow_rate(self, height: float) -> float:
        """
        Calcula el caudal de salida en m³/s.
        
        Args:
            height: Altura del agua sobre el orificio en metros
            
        Returns:
            Caudal en m³/s
        """
        if height <= 0:
            return 0.0
        velocity = self.get_outlet_velocity(height)
        return self.discharge_coefficient * self.outlet_area * velocity
        
    def get_flow_rate_liters_per_second(self, height: float) -> float:
        """
        Calcula el caudal de salida en litros/s.
        
        Args:
            height: Altura del agua sobre el orificio en metros
            
        Returns:
            Caudal en L/s
        """
        return self.get_flow_rate(height) * 1000.0


class TankSimulation:
    """
    Simula el vaciado de un tanque usando la ecuación de Torricelli.
    """
    
    def __init__(self, tank: TankGeometry, flow: TorricelliFlow):
        self.tank = tank
        self.flow = flow
        self.current_volume = tank.volume_liters
        self.time_elapsed = 0.0
        
    def reset(self):
        """Reinicia la simulación."""
        self.current_volume = self.tank.volume_liters
        self.time_elapsed = 0.0
        
    def update(self, dt: float) -> Tuple[float, float]:
        """
        Actualiza el estado del tanque.
        
        Args:
            dt: Paso de tiempo en segundos
            
        Returns:
            Tupla (volumen_actual, altura_actual)
        """
        if self.current_volume <= 0:
            self.current_volume = 0.0
            return 0.0, 0.0
            
        # Obtener altura actual
        current_height = self.tank.get_height_from_volume(self.current_volume)
        
        # Calcular caudal de salida
        flow_rate = self.flow.get_flow_rate_liters_per_second(current_height)
        
        # Actualizar volumen
        volume_lost = flow_rate * dt
        self.current_volume = max(0.0, self.current_volume - volume_lost)
        
        # Actualizar tiempo
        self.time_elapsed += dt
        
        # Retornar estado actual
        new_height = self.tank.get_height_from_volume(self.current_volume)
        return self.current_volume, new_height
        
    def is_empty(self) -> bool:
        """Verifica si el tanque está vacío."""
        return self.current_volume <= 0.1  # Considerar vacío si < 0.1 L

