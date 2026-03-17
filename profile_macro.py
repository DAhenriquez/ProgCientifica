"""
Archivo: profile_macro.py
Propósito: Obtener un perfilado macro de la simulación de partículas 
usando el módulo cProfile de la biblioteca estándar.
"""

import cProfile
import pstats
from drones import simulacion_enjambre

def perfilado_principal():
    """
    Ejecuta la simulación bajo el control de cProfile para 
    identificar funciones costosas (hotspots).
    """
    # 1. Crear el objeto de perfilado
    profiler = cProfile.Profile()
    
    print("--- Iniciando perfilado macro de la simulación ---")
    
    # 2. Ejecutar la función objetivo
    profiler.enable()
    simulacion_enjambre(10000) # Reducimos pasos para un análisis rápido
    profiler.disable()
    
    print("--- Perfilado completado. Generando reporte ---")
    
    # 3. Organizar y mostrar las estadísticas en consola
    stats = pstats.Stats(profiler).sort_stats('tottime') # Ordenado por tiempo propio
    stats.print_stats(15) # Muestra las 15 funciones más lentas
    
    # 4. Guardar resultados para visualización externa (SnakeViz)
    stats.dump_stats("simulacion_macro.prof")
    print("\n[INFO] Los datos detallados se han guardado en 'simulacion_macro.prof'")

if __name__ == "__main__":
    perfilado_principal()