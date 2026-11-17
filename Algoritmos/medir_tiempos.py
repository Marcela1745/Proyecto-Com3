import time
import json
import sys
import os

# Ajuste de ruta para poder importar archivos de la carpeta principal
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from TP01modeloMaraton import Maraton
from estructuras.arbolbinario import ArbolBST
from estructuras.avl import AVL 
from estructuras.heap import MaxHeapMaratones
from estructuras.grafobfs import GrafoBFS
from estructuras.grafodfs import GrafoDFS

def cargar_datos():
    # Intenta cargar desde la carpeta raíz o la carpeta actual
    ruta_json = "Maraton.json"
    if not os.path.exists(ruta_json):
        ruta_json = os.path.join(os.path.dirname(__file__), "..", "Maraton.json")
        
    with open(ruta_json, "r", encoding="utf-8") as f:
        datos = json.load(f)
    maratones = []
    for d in datos:
        maratones.append(Maraton(d["nombre"], d["distancia"], d["ciudad"], d["rating"], d["fecha"]))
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

# 5. Heap (Obtener el tope / máximo rating en O(1))
def medir_heap(heap):
    inicio = time.time()
    heap.ver_tope()
    fin = time.time()
    return (fin - inicio) * 1000

# 6. Grafo BFS (Búsqueda en Amplitud de la red)
def medir_bfs(grafo, origen):
    inicio = time.time()
    grafo.bfs(origen)
    fin = time.time()
    return (fin - inicio) * 1000

# 7. Grafo DFS (Búsqueda en Profundidad de la red)
def medir_dfs(grafo, origen):
    inicio = time.time()
    grafo.dfs(origen)
    fin = time.time()
    return (fin - inicio) * 1000

def main():
    datos_base = cargar_datos()
    nombre_a_buscar = "maratón de buenos aires"
    
    tamanios = [11, 100, 1000, 5000]
    
    print(f"{'Tamaño (N)':<10} | {'Secuencial':<11} | {'Binaria':<9} | {'BST':<9} | {'AVL':<9} | {'Heap (Top)':<11} | {'BFS (Red)':<10} | {'DFS (Red)':<10}")
    print("-" * 95)
    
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
            
        # Carga en Heap
        heap = MaxHeapMaratones()
        for e in datos_grandes:
            heap.insertar(e)
            
        # Carga en Grafos (BFS y DFS)
        grafo_bfs = GrafoBFS()
        grafo_dfs = GrafoDFS()
        for i in range(len(datos_grandes) - 1):
            origen = datos_grandes[i].nombre
            destino = datos_grandes[i+1].nombre
            grafo_bfs.agregar_arista(origen, destino)
            grafo_dfs.agregar_arista(origen, destino)
            
        nodo_inicial = datos_grandes[0].nombre
        
        t_secuencial = medir_secuencial(datos_grandes, nombre_a_buscar)
        t_binaria = medir_binaria(lista_ordenada, nombre_a_buscar)
        t_bst = medir_arbol(arbol_bst, nombre_a_buscar)
        t_avl = medir_avl(arbol_avl, nombre_a_buscar)
        t_heap = medir_heap(heap)
        t_bfs = medir_bfs(grafo_bfs, nodo_inicial)
        t_dfs = medir_dfs(grafo_dfs, nodo_inicial)
        
        print(f"{n:<10} | {t_secuencial:<11.6f} | {t_binaria:<9.6f} | {t_bst:<9.6f} | {t_avl:<9.6f} | {t_heap:<11.6f} | {t_bfs:<10.6f} | {t_dfs:<10.6f}")

if __name__ == "__main__":
    main()
    