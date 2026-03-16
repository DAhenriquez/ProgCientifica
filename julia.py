# Importamos NumPy para cálculos numéricos y operaciones vectorizadas
import numpy as np

# Biblioteca para visualizar datos como imágenes o gráficos
import matplotlib.pyplot as plt

# Biblioteca para medir tiempo de ejecución del algoritmo
import time


# Definimos la función principal que genera el fractal de Julia
def julia_set(c, ancho, altura, x_min, x_max, y_min, y_max, max_iter, enfoque):

    # ---------------------------------------------------------
    # CREACIÓN DEL PLANO COMPLEJO
    # ---------------------------------------------------------

    # Genera 'ancho' puntos equiespaciados entre x_min y x_max
    # Estos valores representan la coordenada real del plano complejo
    x = np.linspace(x_min, x_max, ancho)

    # Genera 'altura' puntos equiespaciados entre y_min y y_max
    # Estos representan la coordenada imaginaria del plano complejo
    y = np.linspace(y_min, y_max, altura)

    # ---------------------------------------------------------
    # ENFOQUE 0 → IMPLEMENTACIÓN MÁS LENTA (DOBLE FOR)
    # ---------------------------------------------------------

    if enfoque == 0:

        # Guardamos el tiempo de inicio para medir rendimiento
        inicio = time.time()

        # Creamos la matriz que almacenará el número de iteraciones
        # que tarda cada punto en divergir
        img = np.zeros((altura, ancho), dtype=float)

        # Recorremos cada columna de la imagen
        for i in range(ancho):

            # Recorremos cada fila de la imagen
            for j in range(altura):

                # Creamos el número complejo inicial z = x + iy
                z = complex(x[i], y[j])

                # Iteramos la ecuación del conjunto de Julia
                for n in range(max_iter):

                    # Si el módulo de z supera 2, el punto diverge
                    if abs(z) > 2:
                        break

                    # Aplicamos la ecuación iterativa del fractal
                    z = z**2 + c

                # Guardamos en la imagen la iteración en que diverge
                img[j, i] = n

    # ---------------------------------------------------------
    # ENFOQUE 1 → USANDO NUMPY + MESHGRID
    # ---------------------------------------------------------

    elif enfoque == 1:

        inicio = time.time()

        # Creamos una malla bidimensional con todas las coordenadas
        # X contiene las coordenadas reales
        # Y contiene las coordenadas imaginarias
        X, Y = np.meshgrid(x, y)

        # Convertimos la malla en números complejos
        Z = X + 1j * Y

        # Matriz donde guardaremos el número de iteraciones
        img = np.zeros(Z.shape)

        # Iteramos el algoritmo del fractal
        for n in range(max_iter):

            # Creamos una máscara booleana que identifica
            # los puntos que aún no han divergido
            mask = np.abs(Z) <= 2

            # Aplicamos la iteración SOLO a esos puntos
            Z[mask] = Z[mask]**2 + c

            # Guardamos la iteración actual en la imagen
            img[mask] = n

    # ---------------------------------------------------------
    # ENFOQUE 2 → VECTORACIÓN OPTIMIZADA CON MÁSCARA PERSISTENTE
    # ---------------------------------------------------------

    elif enfoque == 2:

        inicio = time.time()

        # Creamos la malla del plano complejo
        X, Y = np.meshgrid(x, y)

        # Convertimos a números complejos
        Z = X + 1j * Y

        # Imagen donde guardaremos las iteraciones
        img = np.zeros(Z.shape)

        # Creamos una máscara inicial donde todos los puntos están activos
        mask = np.ones(Z.shape, dtype=bool)

        # Iteramos el algoritmo
        for n in range(max_iter):

            # Actualizamos SOLO los puntos que aún no han divergido
            Z[mask] = Z[mask]**2 + c

            # Detectamos los puntos que divergieron en esta iteración
            escaped = np.abs(Z) > 2

            # Guardamos el número de iteración en que escaparon
            img[mask & escaped] = n

            # Eliminamos esos puntos de futuras iteraciones
            mask = mask & (~escaped)

            # Si todos los puntos divergieron, terminamos antes
            if not mask.any():
                break

    # ---------------------------------------------------------
    # CONTROL DE ERRORES
    # ---------------------------------------------------------

    else:
        raise ValueError('Ingresa un enfoque válido')

    # Guardamos el tiempo final
    fin = time.time()

    # Mostramos cuánto tardó el algoritmo
    print(fin - inicio)

    # Retornamos la matriz que representa el fractal
    return img


# ---------------------------------------------------------
# CONFIGURACIÓN DEL FRACTAL
# ---------------------------------------------------------

# Constante compleja característica del conjunto de Julia
c = -0.7 + 0.27015j


# Ejecutamos la función
fractal = julia_set(
    c,          # constante del fractal
    800,        # ancho de la imagen
    800,        # altura de la imagen
    -1.5,       # límite mínimo eje real
    1.5,        # límite máximo eje real
    -1.5,       # límite mínimo eje imaginario
    1.5,        # límite máximo eje imaginario
    1000,        # máximo número de iteraciones
    2           # enfoque usado
)


# ---------------------------------------------------------
# VISUALIZACIÓN DEL FRACTAL
# ---------------------------------------------------------

# Mostramos la matriz como una imagen
plt.imshow(fractal, cmap="magma", extent=[-1.5, 1.5, -1.5, 1.5])

# Barra de colores para interpretar iteraciones
plt.colorbar()

# Mostramos la imagen
plt.show()