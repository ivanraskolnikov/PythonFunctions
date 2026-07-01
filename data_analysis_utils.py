import numpy as np
import random as rm
import csv

def csv_dat(arch):
    """
    Esta función lee un archivo CSV y devuelve una matriz de NumPy
    con las primeras cuatro columnas de datos.

    - Separa y guarda la primera fila como Encabezado.
    - La primera parte extrae los datos en formato cadena, la segunda
        parte, los organiza en una matriz con formato float (el cambio de tipo se hace
        implicitamente con numpy).
    - No funciona si se tienen datos de tipo NAN o no numericos.
    """
    with open(arch, mode='r') as archivo:
        datos = csv.reader(archivo)
        encabezado = next(datos,None)
        mat_dat = []
        for renglon in datos:
            mat_dat.append(renglon[:4])    
    dat = np.zeros( (len(mat_dat),4) )
    #i renglon y j es el columna
    for i in range(len(mat_dat)):
        for j in range(4):
            dat[i,j] = mat_dat[i][j]
    return dat

def filtro_csv(varios_archivos):
    """
    Esta funcion filtra los archivos de una carpeta mezclada. Lo que arroja
    finalmente es un arreglo con el nombre de los archivos CSV
    """
    filtro = []
    for nombre in varios_archivos:
        if nombre.endswith('.csv'):
            filtro.append(nombre)
    return filtro

def DataGenCSV(ruta):  #./ significa que la ruta por defecto es "aquí", a menos que se indique otra cosa
    """
    Esta función extrae los datos de los archivos tipo csv a partir de la ruta. 
    Los datos numericos son pasados a tipo flotante, mientras que si se 
    encuentran datos de otro tipo, se colocan como nan. No tiene ningún tipo de filtrado, se debe pasar por un filtrado para quitar
    las posibles filas o columnas con tipo nan. 

    Para poder ser usada, requiere que el argumento lleve comillas simples.
    """
    return np.genfromtxt(ruta ,delimiter=',',dtype=float)