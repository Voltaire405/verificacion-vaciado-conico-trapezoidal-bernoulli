"""
Visualizador usando Tkinter para mostrar la simulación de vaciado de tanques.
"""
import tkinter as tk
from tkinter import ttk
import math
from typing import Dict, List, Tuple
from collections import deque


class TankVisualizer:
    """
    Visualizador principal con Tkinter.
    Muestra dos tanques, gráficos y controles.
    """
    
    def __init__(self, on_start_callback, on_pause_callback, on_reset_callback):
        """
        Args:
            on_start_callback: Función a llamar cuando se presiona Start
            on_pause_callback: Función a llamar cuando se presiona Pause
            on_reset_callback: Función a llamar cuando se presiona Reset
        """
        self.on_start = on_start_callback
        self.on_pause = on_pause_callback
        self.on_reset = on_reset_callback
        
        # Crear ventana principal
        self.root = tk.Tk()
        self.root.title("Simulación de Vaciado de Tanques - PyBullet + Torricelli")
        self.root.geometry("1400x900")
        self.root.configure(bg='#2b2b2b')
        
        # Datos para gráficos
        self.max_history_points = 500
        self.time_history = deque(maxlen=self.max_history_points)
        self.volume_x_history = deque(maxlen=self.max_history_points)
        self.volume_y_history = deque(maxlen=self.max_history_points)
        
        # Estado del ganador
        self.winner_announced = False
        
        # Crear UI
        self._create_ui()
        
    def _create_ui(self):
        """Crea todos los elementos de la interfaz."""
        # Frame principal superior - Tanques
        tanks_frame = tk.Frame(self.root, bg='#2b2b2b')
        tanks_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Canvas para Tanque X
        tank_x_frame = tk.Frame(tanks_frame, bg='#1e1e1e', relief=tk.RAISED, borderwidth=2)
        tank_x_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        tk.Label(
            tank_x_frame, 
            text="TANQUE X - Trapezoidal Invertido", 
            font=('Arial', 16, 'bold'),
            bg='#1e1e1e',
            fg='#ffffff'
        ).pack(pady=5)
        
        self.canvas_x = tk.Canvas(tank_x_frame, width=350, height=400, bg='#2b2b2b', highlightthickness=0)
        self.canvas_x.pack(pady=10)
        
        self.label_volume_x = tk.Label(
            tank_x_frame,
            text="Volumen: 1000.0 L",
            font=('Arial', 14),
            bg='#1e1e1e',
            fg='#4CAF50'
        )
        self.label_volume_x.pack(pady=5)
        
        self.label_height_x = tk.Label(
            tank_x_frame,
            text="Altura: 0.00 m",
            font=('Arial', 12),
            bg='#1e1e1e',
            fg='#cccccc'
        )
        self.label_height_x.pack()
        
        # Canvas para Tanque Y
        tank_y_frame = tk.Frame(tanks_frame, bg='#1e1e1e', relief=tk.RAISED, borderwidth=2)
        tank_y_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        tk.Label(
            tank_y_frame,
            text="TANQUE Y - Cónico",
            font=('Arial', 16, 'bold'),
            bg='#1e1e1e',
            fg='#ffffff'
        ).pack(pady=5)
        
        self.canvas_y = tk.Canvas(tank_y_frame, width=350, height=400, bg='#2b2b2b', highlightthickness=0)
        self.canvas_y.pack(pady=10)
        
        self.label_volume_y = tk.Label(
            tank_y_frame,
            text="Volumen: 1000.0 L",
            font=('Arial', 14),
            bg='#1e1e1e',
            fg='#4CAF50'
        )
        self.label_volume_y.pack(pady=5)
        
        self.label_height_y = tk.Label(
            tank_y_frame,
            text="Altura: 0.00 m",
            font=('Arial', 12),
            bg='#1e1e1e',
            fg='#cccccc'
        )
        self.label_height_y.pack()
        
        # Frame inferior - Gráfico y controles
        bottom_frame = tk.Frame(self.root, bg='#2b2b2b')
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Canvas para gráfico
        graph_frame = tk.Frame(bottom_frame, bg='#1e1e1e', relief=tk.RAISED, borderwidth=2)
        graph_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        tk.Label(
            graph_frame,
            text="Gráfico: Volumen vs Tiempo",
            font=('Arial', 14, 'bold'),
            bg='#1e1e1e',
            fg='#ffffff'
        ).pack(pady=5)
        
        self.canvas_graph = tk.Canvas(graph_frame, width=800, height=250, bg='#2b2b2b', highlightthickness=0)
        self.canvas_graph.pack(pady=10, padx=10)
        
        # Frame de controles
        controls_frame = tk.Frame(bottom_frame, bg='#1e1e1e', relief=tk.RAISED, borderwidth=2)
        controls_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=5)
        
        tk.Label(
            controls_frame,
            text="Controles",
            font=('Arial', 14, 'bold'),
            bg='#1e1e1e',
            fg='#ffffff'
        ).pack(pady=10)
        
        # Botones de control
        self.btn_start = tk.Button(
            controls_frame,
            text="▶ INICIAR",
            font=('Arial', 12, 'bold'),
            bg='#4CAF50',
            fg='white',
            width=15,
            height=2,
            command=self._on_start_clicked
        )
        self.btn_start.pack(pady=10, padx=20)
        
        self.btn_pause = tk.Button(
            controls_frame,
            text="⏸ PAUSAR",
            font=('Arial', 12, 'bold'),
            bg='#FF9800',
            fg='white',
            width=15,
            height=2,
            command=self._on_pause_clicked,
            state=tk.DISABLED
        )
        self.btn_pause.pack(pady=10, padx=20)
        
        self.btn_reset = tk.Button(
            controls_frame,
            text="↻ REINICIAR",
            font=('Arial', 12, 'bold'),
            bg='#f44336',
            fg='white',
            width=15,
            height=2,
            command=self._on_reset_clicked
        )
        self.btn_reset.pack(pady=10, padx=20)
        
        # Etiqueta de tiempo
        self.label_time = tk.Label(
            controls_frame,
            text="Tiempo: 0.0 s",
            font=('Arial', 14, 'bold'),
            bg='#1e1e1e',
            fg='#2196F3'
        )
        self.label_time.pack(pady=20)
        
        # Etiqueta de ganador
        self.label_winner = tk.Label(
            controls_frame,
            text="",
            font=('Arial', 16, 'bold'),
            bg='#1e1e1e',
            fg='#FFD700'
        )
        self.label_winner.pack(pady=20)
        
    def _on_start_clicked(self):
        """Callback para botón Start."""
        self.btn_start.config(state=tk.DISABLED)
        self.btn_pause.config(state=tk.NORMAL)
        self.winner_announced = False
        self.label_winner.config(text="")
        self.on_start()
        
    def _on_pause_clicked(self):
        """Callback para botón Pause."""
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED)
        self.on_pause()
        
    def _on_reset_clicked(self):
        """Callback para botón Reset."""
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED)
        self.winner_announced = False
        self.label_winner.config(text="")
        self.time_history.clear()
        self.volume_x_history.clear()
        self.volume_y_history.clear()
        self.on_reset()
        
    def _draw_trapezoidal_tank(self, canvas: tk.Canvas, volume_percent: float):
        """Dibuja el tanque trapezoidal invertido."""
        canvas.delete("all")
        
        # Dimensiones del canvas
        width = 350
        height = 400
        
        # Dimensiones del tanque (en píxeles)
        tank_height = 300
        tank_top_width = 200
        tank_bottom_width = 80
        
        # Posición central
        center_x = width / 2
        base_y = height - 50
        top_y = base_y - tank_height
        
        # Coordenadas del tanque
        top_left_x = center_x - tank_top_width / 2
        top_right_x = center_x + tank_top_width / 2
        bottom_left_x = center_x - tank_bottom_width / 2
        bottom_right_x = center_x + tank_bottom_width / 2
        
        # Dibujar contorno del tanque
        canvas.create_line(
            top_left_x, top_y,
            bottom_left_x, base_y,
            width=3, fill='#8B4513'
        )
        canvas.create_line(
            top_right_x, top_y,
            bottom_right_x, base_y,
            width=3, fill='#8B4513'
        )
        canvas.create_line(
            top_left_x, top_y,
            top_right_x, top_y,
            width=3, fill='#8B4513'
        )
        
        # Dibujar agua
        if volume_percent > 0:
            water_height = tank_height * volume_percent
            water_y = base_y - water_height
            
            # Calcular ancho del agua a esta altura
            ratio = water_height / tank_height
            water_width = tank_bottom_width + (tank_top_width - tank_bottom_width) * ratio
            water_left_x = center_x - water_width / 2
            water_right_x = center_x + water_width / 2
            
            # Polígono del agua
            canvas.create_polygon(
                bottom_left_x, base_y,
                bottom_right_x, base_y,
                water_right_x, water_y,
                water_left_x, water_y,
                fill='#1E90FF',
                outline='#1E90FF'
            )
            
            # Superficie del agua (ondulada)
            canvas.create_line(
                water_left_x, water_y,
                water_right_x, water_y,
                width=2, fill='#4169E1'
            )
            
        # Dibujar grifo
        faucet_y = base_y + 10
        canvas.create_rectangle(
            center_x - 5, base_y,
            center_x + 5, faucet_y,
            fill='#696969', outline='#696969'
        )
        canvas.create_oval(
            center_x - 8, faucet_y - 5,
            center_x + 8, faucet_y + 5,
            fill='#696969', outline='#696969'
        )
        
    def _draw_conical_tank(self, canvas: tk.Canvas, volume_percent: float):
        """Dibuja el tanque cónico."""
        canvas.delete("all")
        
        # Dimensiones del canvas
        width = 350
        height = 400
        
        # Dimensiones del tanque (en píxeles)
        tank_height = 300
        tank_bottom_width = 200
        tank_top_width = 80
        
        # Posición central
        center_x = width / 2
        base_y = height - 50
        top_y = base_y - tank_height
        
        # Coordenadas del tanque
        top_left_x = center_x - tank_top_width / 2
        top_right_x = center_x + tank_top_width / 2
        bottom_left_x = center_x - tank_bottom_width / 2
        bottom_right_x = center_x + tank_bottom_width / 2
        
        # Dibujar contorno del tanque
        canvas.create_line(
            top_left_x, top_y,
            bottom_left_x, base_y,
            width=3, fill='#8B4513'
        )
        canvas.create_line(
            top_right_x, top_y,
            bottom_right_x, base_y,
            width=3, fill='#8B4513'
        )
        canvas.create_line(
            top_left_x, top_y,
            top_right_x, top_y,
            width=3, fill='#8B4513'
        )
        
        # Dibujar agua
        if volume_percent > 0:
            water_height = tank_height * volume_percent
            water_y = base_y - water_height
            
            # Calcular ancho del agua a esta altura
            ratio = water_height / tank_height
            water_width = tank_bottom_width + (tank_top_width - tank_bottom_width) * ratio
            water_left_x = center_x - water_width / 2
            water_right_x = center_x + water_width / 2
            
            # Polígono del agua
            canvas.create_polygon(
                bottom_left_x, base_y,
                bottom_right_x, base_y,
                water_right_x, water_y,
                water_left_x, water_y,
                fill='#1E90FF',
                outline='#1E90FF'
            )
            
            # Superficie del agua
            canvas.create_line(
                water_left_x, water_y,
                water_right_x, water_y,
                width=2, fill='#4169E1'
            )
            
        # Dibujar grifo
        faucet_y = base_y + 10
        canvas.create_rectangle(
            center_x - 5, base_y,
            center_x + 5, faucet_y,
            fill='#696969', outline='#696969'
        )
        canvas.create_oval(
            center_x - 8, faucet_y - 5,
            center_x + 8, faucet_y + 5,
            fill='#696969', outline='#696969'
        )
        
    def _draw_graph(self):
        """Dibuja el gráfico de volumen vs tiempo."""
        self.canvas_graph.delete("all")
        
        if len(self.time_history) < 2:
            return
            
        # Dimensiones del gráfico
        width = 800
        height = 250
        margin = 40
        graph_width = width - 2 * margin
        graph_height = height - 2 * margin
        
        # Dibujar ejes
        self.canvas_graph.create_line(
            margin, height - margin,
            width - margin, height - margin,
            width=2, fill='#ffffff'
        )
        self.canvas_graph.create_line(
            margin, margin,
            margin, height - margin,
            width=2, fill='#ffffff'
        )
        
        # Etiquetas de ejes
        self.canvas_graph.create_text(
            width / 2, height - 10,
            text="Tiempo (s)",
            fill='#ffffff',
            font=('Arial', 10)
        )
        self.canvas_graph.create_text(
            15, height / 2,
            text="Volumen (L)",
            fill='#ffffff',
            font=('Arial', 10),
            angle=90
        )
        
        # Escalar datos
        max_time = max(self.time_history)
        if max_time == 0:
            max_time = 1
            
        max_volume = 1000.0
        
        # Dibujar líneas de cuadrícula
        for i in range(5):
            y = margin + (graph_height * i / 4)
            self.canvas_graph.create_line(
                margin, y,
                width - margin, y,
                fill='#444444',
                dash=(2, 4)
            )
            vol_label = int(max_volume * (1 - i / 4))
            self.canvas_graph.create_text(
                margin - 10, y,
                text=str(vol_label),
                fill='#cccccc',
                font=('Arial', 8),
                anchor='e'
            )
            
        # Dibujar datos de Tanque X (verde)
        points_x = []
        for i, (t, v) in enumerate(zip(self.time_history, self.volume_x_history)):
            x = margin + (t / max_time) * graph_width
            y = height - margin - (v / max_volume) * graph_height
            points_x.append((x, y))
            
        if len(points_x) > 1:
            for i in range(len(points_x) - 1):
                self.canvas_graph.create_line(
                    points_x[i][0], points_x[i][1],
                    points_x[i+1][0], points_x[i+1][1],
                    fill='#4CAF50',
                    width=2
                )
                
        # Dibujar datos de Tanque Y (azul)
        points_y = []
        for i, (t, v) in enumerate(zip(self.time_history, self.volume_y_history)):
            x = margin + (t / max_time) * graph_width
            y = height - margin - (v / max_volume) * graph_height
            points_y.append((x, y))
            
        if len(points_y) > 1:
            for i in range(len(points_y) - 1):
                self.canvas_graph.create_line(
                    points_y[i][0], points_y[i][1],
                    points_y[i+1][0], points_y[i+1][1],
                    fill='#2196F3',
                    width=2
                )
                
        # Leyenda
        self.canvas_graph.create_line(
            width - 150, 20,
            width - 120, 20,
            fill='#4CAF50',
            width=3
        )
        self.canvas_graph.create_text(
            width - 110, 20,
            text="Tanque X",
            fill='#4CAF50',
            font=('Arial', 10),
            anchor='w'
        )
        
        self.canvas_graph.create_line(
            width - 150, 40,
            width - 120, 40,
            fill='#2196F3',
            width=3
        )
        self.canvas_graph.create_text(
            width - 110, 40,
            text="Tanque Y",
            fill='#2196F3',
            font=('Arial', 10),
            anchor='w'
        )
        
    def update(self, state: Dict):
        """
        Actualiza la visualización con el estado actual.
        
        Args:
            state: Diccionario con estado de la simulación
        """
        # Actualizar datos históricos
        self.time_history.append(state['time'])
        self.volume_x_history.append(state['tank_x']['volume'])
        self.volume_y_history.append(state['tank_y']['volume'])
        
        # Actualizar tanques
        volume_percent_x = state['tank_x']['volume'] / 1000.0
        volume_percent_y = state['tank_y']['volume'] / 1000.0
        
        self._draw_trapezoidal_tank(self.canvas_x, volume_percent_x)
        self._draw_conical_tank(self.canvas_y, volume_percent_y)
        
        # Actualizar etiquetas
        self.label_volume_x.config(text=f"Volumen: {state['tank_x']['volume']:.1f} L")
        self.label_height_x.config(text=f"Altura: {state['tank_x']['height']:.3f} m")
        
        self.label_volume_y.config(text=f"Volumen: {state['tank_y']['volume']:.1f} L")
        self.label_height_y.config(text=f"Altura: {state['tank_y']['height']:.3f} m")
        
        self.label_time.config(text=f"Tiempo: {state['time']:.1f} s")
        
        # Actualizar gráfico
        self._draw_graph()
        
        # Mostrar ganador
        if state['winner'] and not self.winner_announced:
            if state['winner'] == 'X':
                self.label_winner.config(text="🏆 TANQUE X\nSE VACIÓ PRIMERO!")
            elif state['winner'] == 'Y':
                self.label_winner.config(text="🏆 TANQUE Y\nSE VACIÓ PRIMERO!")
            else:
                self.label_winner.config(text="🏆 EMPATE!")
            self.winner_announced = True
            self.btn_pause.config(state=tk.DISABLED)
            self.btn_start.config(state=tk.DISABLED)
            
    def run(self):
        """Inicia el loop principal de Tkinter."""
        self.root.mainloop()
        
    def get_root(self):
        """Retorna la ventana raíz para integración con el loop principal."""
        return self.root

