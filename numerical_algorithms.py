import numpy as np
import random as rm
import csv

def deriv_sim(f,x):
    """
    Derivada simetrica de primer ordenn. Supone un dominio homogeneo. 
    Método usado: https://en.wikipedia.org/wiki/Finite_difference_coefficient
    """
    df = np.zeros_like(f)
    for i in range(1,len(x)-1):
        df[i] = (f[i+1]-f[i-1])/(x[i+1]-x[i-1])
    df[0] = (f[1]-f[0])/(x[1]-x[0])
    df[-1] = -(f[-2]-f[-1])/(x[-1]-x[-2])
    return df


def deriv_h4(f,x):
    """
    Derivada simétrica de cuarto orden (buena precisión). Supone que el intervalo del dominio es igualmente espaciado, es decir
    el dominio es homogeneo en el espaciado. 
    Método usado: https://en.wikipedia.org/wiki/Finite_difference_coefficient
    """
    df = np.zeros_like(f)                                  #Crea un arreglo de ceros del mismo tamaño que el array f
    h = x[1]-x[0]
    for i in range(2,len(f)-2):
        df[i] = f[i-2] - 8*f[i-1] + 8*f[i+1] - f[i+2]
    df = df/(12*h)

    # Asignación de valores en los extremos de la derivada. Se está usando la derivada izquierda y derecha para los extremos, también 
    # de orden 4. 
    df[0] = -(25/12)*f[0] + 4*f[1] - 3*f[2] + (4/3)*f[3] - 0.25*f[4]
    df[1] = -(25/12)*f[1] + 4*f[2] - 3*f[3] + (4/3)*f[4] - 0.25*f[5]
    df[-1] = (25/12)*f[-1] - 4*f[-2] + 3*f[-3] - (4/3)*f[-4] + 0.25*f[-5]
    df[-2] = (25/12)*f[-2] - 4*f[-3] + 3*f[-4] - (4/3)*f[-5] + 0.25*f[-6]
    
    return df

def integra_h2(f,x):
    """
    Esta función integra una función, aproximandola con polinomios. Excelente precisión. 
    Cálcula los extremos a parte. 
    Método usado: https://es.wikipedia.org/wiki/Integraci%C3%B3n_num%C3%A9rica
    """
    integral , h = 0 , x[1]-x[0]
    for i in range(1,len(x)-1):
        integral += f[i+1] + 22*f[i] + f[i-1]
    integral += 0.5*(17*f[0] + 7*f[1] + f[2] - f[3])
    integral += 0.5*(17*f[-1] + 7*f[-2] + f[-3] - f[-4])
    return integral*h/24
