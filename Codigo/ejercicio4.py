import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------------
# Función correspondiente al ejercicio 4
# --------------------------------------------------------
def f(x):
    return x*np.cos(x) - np.sin(x)

# --------------------------------------------------------
# Método de Bisección
# --------------------------------------------------------
def biseccion(a, b, tol, max_iter):
    info = []

    # El proceso divide el intervalo repetidamente
    for i in range(max_iter):
        m = (a + b) / 2
        info.append([i+1, a, b, m, f(m)])

        if abs(f(m)) < tol:
            break

        if f(a)*f(m) < 0:
            b = m
        else:
            a = m

    return info, m

# --------------------------------------------------------
# Método de Newton
# --------------------------------------------------------
def newton(x0, tol, max_iter):
    tabla = []

    # Derivada teórica de la función
    df = lambda x: np.cos(x) - x*np.sin(x) - np.cos(x)

    # Se aplica la fórmula clásica para actualizar el valor
    for i in range(max_iter):
        x1 = x0 - f(x0)/df(x0)
        tabla.append([i+1, x0, x1, f(x0)])

        if abs(x1 - x0) < tol:
            break
        x0 = x1

    return tabla, x1

# --------------------------------------------------------
# Método de la Secante
# --------------------------------------------------------
def secante(x0, x1, tol, max_iter):
    historial = []

    # Aproximación sucesiva sin necesidad de derivadas
    for i in range(max_iter):
        x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
        historial.append([i+1, x0, x1, x2, f(x2)])

        if abs(x2 - x1) < tol:
            break

        x0, x1 = x1, x2

    return historial, x2

# --------------------------------------------------------
# Gráfico informativo de la función
# --------------------------------------------------------
def graficar():
    x = np.linspace(-10, 10, 400)
    plt.figure(figsize=(7,4))
    plt.plot(x, f(x))
    plt.axhline(0, color="black")
    plt.grid(True)
    plt.title("Función del Ejercicio 4")
    plt.show()

# --------------------------------------------------------
# Ejecución
# --------------------------------------------------------
if __name__ == "__main__":
    graficar()

    datos_b, r_b = biseccion(2, 4, 1e-6, 50)
    datos_n, r_n = newton(3, 1e-6, 50)
    datos_s, r_s = secante(2, 4, 1e-6, 50)

    print("Resultado Bisección:", r_b)
    print("Resultado Newton:", r_n)
    print("Resultado Secante:", r_s)
