import time
import json
import sys
import os

# Ajuste de ruta para poder importar archivos de la carpeta principal
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from TP01modeloMaraton import Maraton
from estructuras.arbolbinario import ArbolBST
from estructuras.avl import AVL 

def cargar_datos():
    # Intenta cargar desde la carpeta raíz o la carpeta actual
    ruta_json = "Maraton.json"
    if not os.path.exists(ruta_json):
        ruta_json = os.path.join(os.path.dirname(__file__), "..", "Maraton.json")
        
    with open(ruta_json, "r", encoding="utf-8") as f:
        datos = json.load(f)
    maratones = []
    for d in datos:
        maratones.append(Maraton(d["nombre"], d["distancia"], d["ciudad"], d["rating"], d["anio"]))
    return maratones

# 1. Búsqueda Secuencial
def medir_secuencial(lista, nombre):
    inicio = time.time()
    for m in lista:
        if m.nombre.lower() == nombre.lower():
            break
    fin = time.time()
    return (fin - inicio) * 1000

# 2. Búsqueda Binaria
def medir_binaria(lista_ordenada, nombre):
    inicio = time.time()
    izq = 0
    der = len(lista_ordenada) - 1
    buscado = nombre.lower()
    while izq <= der:
        medio = (izq + der) // 2
        valor_medio = lista_ordenada[medio].nombre.lower()
        if valor_medio == buscado:
            break
        elif valor_medio < buscado:
            izq = medio + 1
        else:
            der = medio - 1
    fin = time.time()
    return (fin - inicio) * 1000

# 3. Búsqueda en Árbol BST
def medir_arbol(arbol, nombre):
    inicio = time.time()
    arbol.buscar(nombre.lower(), clave=lambda e: e.nombre.lower())
    fin = time.time()
    return (fin - inicio) * 1000

# 4. Búsqueda en Árbol AVL
def medir_avl(arbol_avl, nombre):
    inicio = time.time()
    arbol_avl.buscar(nombre.lower(), clave=lambda e: e.nombre.lower())
    fin = time.time()
    return (fin - inicio) * 1000

def main():
    datos_base = cargar_datos()
    nombre_a_buscar = "maratón de buenos aires"
    
    tamanios = [11, 100, 1000, 5000]
    
    print(f"{'Tamaño (N)':<10} | {'Secuencial (ms)':<15} | {'Binaria (ms)':<13} | {'BST (ms)':<12} | {'AVL (ms)':<12}")
    print("-" * 75)
    
    for n in tamanios:
        multiplicador = (n // len(datos_base)) + 1
        datos_grandes = (datos_base * multiplicador)[:n]
        
        lista_ordenada = sorted(datos_grandes, key=lambda e: e.nombre.lower())
        
        # Carga en BST
        arbol_bst = ArbolBST()
        for e in datos_grandes:
            arbol_bst.insertar(e, clave=lambda e: e.nombre.lower())
            
        # Carga en AVL
        arbol_avl = AVL()
        for e in datos_grandes:
            arbol_avl.insertar(e, clave=lambda e: e.nombre.lower())
            
        t_secuencial = medir_secuencial(datos_grandes, nombre_a_buscar)
        t_binaria = medir_binaria(lista_ordenada, nombre_a_buscar)
        t_bst = medir_arbol(arbol_bst, nombre_a_buscar)
        t_avl = medir_avl(arbol_avl, nombre_a_buscar)
        
        print(f"{n:<10} | {t_secuencial:<15.6f} | {t_binaria:<13.6f} | {t_bst:<12.6f} | {t_avl:<12.6f}")

if __name__ == "__main__":
    main()