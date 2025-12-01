import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------------
# Función matemática del ejercicio 1
# --------------------------------------------------------
def f(x):
    return x**3 - 9*x + 3

# --------------------------------------------------------
# Método de Bisección
# --------------------------------------------------------
def biseccion(a, b, tol, max_iter):
    valores = []
    
    # Se repite el proceso cerrando el intervalo hasta cumplir la tolerancia
    for i in range(max_iter):
        punto_medio = (a + b) / 2
        valores.append([i+1, a, b, punto_medio, f(punto_medio)])
        
        # Si la función cambia de signo, la raíz está en ese subintervalo
        if np.abs(f(punto_medio)) < tol:
            break
        if f(a) * f(punto_medio) < 0:
            b = punto_medio
        else:
            a = punto_medio
    return valores, punto_medio

# --------------------------------------------------------
# Método de Newton-Raphson
# --------------------------------------------------------
def newton(x0, tol, max_iter):
    datos = []
    
    # Derivada analítica de la función
    df = lambda x: 3*x**2 - 9
    
    # Se aplica la fórmula de Newton usando el valor actual
    for i in range(max_iter):
        x1 = x0 - f(x0)/df(x0)
        datos.append([i+1, x0, x1, f(x0)])
        
        if np.abs(x1 - x0) < tol:
            break
        x0 = x1
    return datos, x1

# --------------------------------------------------------
# Método de la Secante
# --------------------------------------------------------
def secante(x0, x1, tol, max_iter):
    historial = []
    
    # Se generan aproximaciones sucesivas sin usar derivadas
    for i in range(max_iter):
        x2 = x1 - f(x1) * (x1 - x0)/(f(x1) - f(x0))
        historial.append([i+1, x0, x1, x2, f(x2)])
        
        if np.abs(x2 - x1) < tol:
            break
        
        x0, x1 = x1, x2
    return historial, x2

# --------------------------------------------------------
# Gráfica de la función
# --------------------------------------------------------
def graficar():
    x = np.linspace(-5, 5, 400)
    plt.figure(figsize=(7,4))
    plt.plot(x, f(x))
    plt.axhline(0, color="black")
    plt.title("Función del Ejercicio 1")
    plt.grid()
    plt.show()

# --------------------------------------------------------
# Ejecución principal
# --------------------------------------------------------
if __name__ == "__main__":
    graficar()

    datos_b, r_b = biseccion(-5, 5, 1e-6, 50)
    datos_n, r_n = newton(0.5, 1e-6, 50)
    datos_s, r_s = secante(-2, 2, 1e-6, 50)

    print("Raíz por Bisección:", r_b)
    print("Raíz por Newton:", r_n)
    print("Raíz por Secante:", r_s)
