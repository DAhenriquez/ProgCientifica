import math
import random

class Particle:
    """Representa una partícula individual en un espacio 2D."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)

    def move(self):
        """Actualiza la posición basada en la velocidad."""
        self.x += self.vx
        self.y += self.vy

def calculate_distance(p1, p2):
    """
    Calcula la distancia euclidiana entre dos objetos Particle.
    Involucra operaciones de punto flotante intensivas.
    """
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def update_physics(particles, interaction_radius=1.0):
    """
    Calcula las interacciones de proximidad entre todas las partículas.
    
    Algoritmo: Fuerza bruta O(N^2).
    Propósito: Generar un cuello de botella para análisis con cProfile y py-spy.
    """
    for p1 in particles:
        for p2 in particles:
            if p1 is p2:
                continue
            
            distance = calculate_distance(p1, p2)
            
            if distance < interaction_radius:
                # Simulación de fuerza de repulsión básica
                p1.vx += (p1.x - p2.x) * 0.01
                p1.vy += (p1.y - p2.y) * 0.01

def init_particles(n_particles):
    """Genera una lista de partículas en posiciones aleatorias."""
    return [Particle(random.uniform(0, 100), random.uniform(0, 100)) 
            for _ in range(n_particles)]
