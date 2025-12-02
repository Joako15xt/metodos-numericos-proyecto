import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------------
# Función objetivo del ejercicio 3
# --------------------------------------------------------
def f(x):
    return np.sin(x) - 0.3

# --------------------------------------------------------
# Bisección
# --------------------------------------------------------
def biseccion(a, b, tol, max_iter):
    tabla = []

    # Repetimos hasta que el intervalo sea suficientemente pequeño
    for i in range(max_iter):
        p = (a + b) / 2
        tabla.append([i+1, a, b, p, f(p)])

        if abs(f(p)) < tol:
            break

        # Selección del nuevo intervalo basado en el cambio de signo
        if f(a)*f(p) < 0:
            b = p
        else:
            a = p

    return tabla, p

# --------------------------------------------------------
# Newton-Raphson
# --------------------------------------------------------
def newton(x0, tol, max_iter):
    datos = []

    # Derivada de la función (coseno)
    df = lambda x: np.cos(x)

    # Actualización de la aproximación
    for i in range(max_iter):
        x1 = x0 - f(x0)/df(x0)
        datos.append([i+1, x0, x1, f(x0)])

        if abs(x1 - x0) < tol:
            break
        x0 = x1

    return datos, x1

# --------------------------------------------------------
# Secante
# --------------------------------------------------------
def secante(x0, x1, tol, max_iter):
    lista = []

    # La secante no usa derivada, solo evalúa la función
    for i in range(max_iter):
        x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
        lista.append([i+1, x0, x1, x2, f(x2)])

        if abs(x2 - x1) < tol:
            break

        x0, x1 = x1, x2

    return lista, x2

# --------------------------------------------------------
# Gráfica de la función
# --------------------------------------------------------
def graficar():
    x = np.linspace(0, 5, 400)
    plt.figure(figsize=(7,4))
    plt.plot(x, f(x))
    plt.axhline(0, color="black")
    plt.title("Función del Ejercicio 3")
    plt.grid(True)
    plt.show()

# --------------------------------------------------------
# Programa principal
# --------------------------------------------------------
if __name__ == "__main__":
    graficar()

    datos_b, r_b = biseccion(0, 2, 1e-6, 50)
    datos_n, r_n = newton(1, 1e-6, 50)
    datos_s, r_s = secante(0, 2, 1e-6, 50)

    print("Raíz usando Bisección:", r_b)
    print("Raíz con Newton:", r_n)
    print("Raíz usando Secante:", r_s)
    