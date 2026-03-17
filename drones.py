import time
import cProfile
import random
import numpy as np

# Constantes físicas
GRAVEDAD = 9.81

def calcular_telemetria(id_p, x0, y0, h0, v0x, v0y, t):
    """Calcula la posición 3D en caída libre."""
    # Fórmulas de movimiento rectilíneo y caída libre
    x = x0 + v0x * t
    y = y0 + v0y * t
    z = h0 - 0.5 * GRAVEDAD * (t**2)
    
    return {
        'id': id_p,
        't': t,
        'x': x,
        'y': y,
        'z': max(0, z) # Evitamos z negativa
    }

def simulacion_enjambre(n_drones, dt=0.01):
    base_datos_telemetria =np.array([])
    
    for i in range(n_drones):
        # Condiciones iniciales aleatorias para cada dron
        x0, y0 = random.uniform(0, 1000), random.uniform(0, 1000)
        h0 = random.uniform(100, 500)
        v0x, v0y = random.uniform(-5, 5), random.uniform(-5, 5)
        
        t = 0.0
        z = h0
        
        # Bucle de caída libre
        while z > 0:
            registro = calcular_telemetria(i, x0, y0, h0, v0x, v0y, t)
            base_datos_telemetria.np.append(registro)
            
            z = registro['z']
            t += dt
            
    return base_datos_telemetria


if __name__ == "__main__":
    # 1 y 2. Medición global para el caso grande (¡Cuidado con la RAM!)
    # Nota: 500.000 drones podría agotar tu RAM. Prueba con 50.000 primero.
    N_DRONES = 10000 
    
    print(f"Iniciando simulación para {N_DRONES} drones...")
    inicio = time.time()
    data = simulacion_enjambre(N_DRONES)
    fin = time.time()
    
    print(f"Tiempo total: {fin - inicio:.4f} segundos")
    print(f"Registros generados: {len(data)}")



#Caso de Estudio: Simulación de Telemetría IoT para Enjambres de Drones

#Una startup de logística tecnológica está diseñando el backend para monitorear su nueva flota de drones de reparto. Como parte de las pruebas de estrés del sistema, necesitan generar datos de telemetría simulados.

#Para este ensayo, se simulará la maniobra de "descenso de paquete". Miles de drones, volando a una altitud de crucero h0 con velocidades horizontales aleatorias, sueltan sus paquetes simultáneamente. El sistema IoT debe rastrear la trayectoria 3D de cada paquete en caída libre para asegurar que las proyecciones de aterrizaje sean correctas.

#El equipo de análisis de datos requiere un nivel de granularidad extremo para entrenar sus modelos de machine learning. Exigen que el script calcule y guarde en la memoria el estado completo de 500000 paquetes, muestreados cada 0.01 segundos, hasta que toquen el suelo.