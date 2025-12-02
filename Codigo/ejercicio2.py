import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------------
# Función del ejercicio 2
# --------------------------------------------------------
def f(x):
    return np.exp(-x) - x

# --------------------------------------------------------
# Método de Bisección
# --------------------------------------------------------
def biseccion(a, b, tol, max_iter):
    pasos = []

    # Se analiza en cada iteración cómo evoluciona el intervalo
    for i in range(max_iter):
        m = (a + b) / 2
        pasos.append([i+1, a, b, m, f(m)])

        # Si la función en el punto medio es cercana a cero, se detiene
        if abs(f(m)) < tol:
            break

        # Se detecta el subintervalo donde hay cambio de signo
        if f(a)*f(m) < 0:
            b = m
        else:
            a = m

    return pasos, m

# --------------------------------------------------------
# Método de Newton-Raphson
# --------------------------------------------------------
def newton(x0, tol, max_iter):
    registros = []

    # Derivada exacta de la función
    df = lambda x: -np.exp(-x) - 1

    # Generación de aproximaciones por Newton
    for i in range(max_iter):
        x1 = x0 - f(x0)/df(x0)
        registros.append([i+1, x0, x1, f(x0)])

        if abs(x1 - x0) < tol:
            break
        x0 = x1

    return registros, x1

# --------------------------------------------------------
# Método de la Secante
# --------------------------------------------------------
def secante(x0, x1, tol, max_iter):
    lista = []

    # Construcción del nuevo punto aplicando la fórmula de la secante
    for i in range(max_iter):
        x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
        lista.append([i+1, x0, x1, x2, f(x2)])

        if abs(x2 - x1) < tol:
            break

        x0, x1 = x1, x2

    return lista, x2

# --------------------------------------------------------
# Gráfica principal del ejercicio
# --------------------------------------------------------
def graficar():
    x = np.linspace(-2, 2, 400)
    plt.figure(figsize=(7,4))
    plt.plot(x, f(x))
    plt.axhline(0, color='black')
    plt.title("Función del Ejercicio 2")
    plt.grid(True)
    plt.show()

# --------------------------------------------------------
# Punto de entrada
# --------------------------------------------------------
if __name__ == "__main__":
    graficar()

    datos_b, r_b = biseccion(0, 1, 1e-6, 50)
    datos_n, r_n = newton(0.5, 1e-6, 50)
    datos_s, r_s = secante(0, 1, 1e-6, 50)

    print("Raíz por Bisección:", r_b)
    print("Raíz con Newton:", r_n)
    print("Raíz con Secante:", r_s)
