from particulas import init_particles, update_physics
import time

def main(n_particles, iterations):
    """Función principal para ejecutar la simulación de partículas."""
    particles = init_particles(n_particles)
    
    # Simulación de varias iteraciones para generar carga de trabajo
    for _ in range(iterations):
        update_physics(particles)


if __name__ == "__main__":
   start_time = time.time()
   main(500, 1000)
   end_time = time.time()
   print(f"Tiempo total: {end_time - start_time} segundos")



#Actividad 1

#Pregunta: Registra tu tiempo de ejecución. ¿Observas variaciones al ejecutarlo varias veces? Justifica basándote en procesos de fondo o recursos del sistema.

#Al ejecutar el programa varias veces, es común observar variaciones en el tiempo de ejecución. Estas variaciones pueden ser causadas por varios factores relacionados con los procesos de fondo y los recursos del sistema: el uso de bucles for anidados en la función update_physics (complejidad O(n²)) genera una fuerte carga en la cpu, lo que hace que el sistema asigne recursos de distinta forma en cada ejecución, las otras tareas que realiza el SO también pueden afectar el rendimiento (procesos en 2do plano por ej), la gestión de memoria y caché L1 y L2 también puede influir, la aleatoriedad en la generación de partículas puede llevar a diferentes patrones de interacción, lo que también puede afectar el tiempo de ejecución.

#Actividad 2: Profiling Macro con cProfile

#Instrucciones: Identificaremos qué funciones son las más costosas.

#    Ejecuta el script de simulación utilizando cProfile para obtener una visión macro del tiempo de ejecución.

#    Pregunta: Identifica los "puntos críticos" (hotspots). ¿Cuál es la función que consume más tiempo y cuántas veces fue llamada?

#    Analiza si el problema es el número de llamadas (frecuencia) o el tiempo propio de la función (complejidad).

#La función que consume más tiempo es calculate_distance, con un total de 24 950 000 llamadas y un tottime de 8.968 segundos. El problema radica en la frecuencia de llamadas (debido a los bucles anidados).

#El problema principal es la frecuencia de las llamadas, derivada de la complejidad algorítmica O(N2) del bucle anidado. Aunque calculate_distance es una función con una complejidad interna baja (operaciones aritméticas simples), el hecho de ejecutarse 24.95 millones de veces satura el procesador. En Python, el costo de gestión de tantas llamadas a funciones (overhead) es masivo, lo que convierte a una función 'ligera' en el punto más crítico del programa.

#math.sqrt solo consume 2.171 seg y se ejecuta 24.95 millones de veces, lo que indica que el tiempo total se debe principalmente a la cantidad de llamadas, no a la complejidad de la función en sí.
#calculate_distance tiene 6.797 seg que reparte entre restas, potencias y sobre todo en la gestión de llamadas, lo que refuerza la conclusión de que el problema es la frecuencia de llamadas, no la complejidad de la función.

#Actividad 3: Inspección en Vivo y Flame Graphs con py-spy

#Instrucciones: Visualizaremos el uso de recursos en tiempo real sin detener el proceso.

#    Ejecuta la simulación en una terminal y, en otra, utiliza py-spy top para observar el consumo de CPU y memoria en vivo.
    #comando: sudo $(which py-spy) top -- python3 main.py

#calculate_distance (75.00% %Own / 75.00% %Total): Esto indica que el procesador pasa las 3/4 partes de su tiempo ejecutando las líneas de código dentro de esta función. Es el cuello de botella absoluto.

#update_physics (25.00% %Own / 100.00% %Total): * El 100% Total significa que esta función es la "madre" de casi todo el trabajo (lo cual es lógico, porque ella llama a calculate_distance).

#    El 25% Own es muy interesante: nos dice que el simple hecho de manejar los bucles for p1 in particles y for p2 in particles ya consume una cuarta parte del esfuerzo total de la CPU, incluso sin contar el cálculo de la distancia en sí.


#    Genera un Flame Graph exportable: py-spy record -o perfil_particulas.svg --pid <PID>.
#sudo $(which py-spy) record -o perfil_particulas.svg -- python3 main.py

#    Pregunta: Observa el ancho de las barras en el Flame Graph. ¿Coincide la jerarquía visual con los datos obtenidos en cProfile?
#Sí, coincide plenamente. La jerarquía visual refleja la estructura de llamadas: main → update_physics → calculate_distance.

#Al analizar el ancho, se observa que la barra de calculate_distance es la más predominante, lo que ratifica visualmente el alto tottime y la enorme cantidad de llamadas identificadas en cProfile. El gráfico deja claro que el programa no está "haciendo muchas cosas distintas", sino que está "atrapado" casi todo el tiempo en una sola operación de cálculo geométrico dentro de un bucle masivo.