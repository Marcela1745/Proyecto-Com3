import json
import unicodedata
from TP01modeloMaraton import Maraton
from estructuras.arbolbinario import ArbolBST
from estructuras.avl import AVL
from estructuras.arbol_general import ArbolGeneral
from estructuras.heap import MaxHeapMaratones
from estructuras.grafobfs import GrafoBFS
from estructuras.grafodfs import GrafoDFS
from estructuras.dijkstra import GrafoDijkstra  # <-- Módulo independiente de Dijkstra


def normalizar(texto):
    """Función para eliminar tildes y pasar a minúsculas."""
    if not texto:
        return ""
    nfkd = unicodedata.normalize('NFKD', str(texto))
    return "".join([c for c in nfkd if not unicodedata.combining(c)]).lower()


def cargar_datos():
    with open("Maraton.json", "r", encoding="utf-8") as f:
        datos = json.load(f)
    maratones = []
    for d in datos:
        anio_o_fecha = d.get("anio", d.get("fecha"))
        maratones.append(
            Maraton(
                d["nombre"],
                d["distancia"],
                d["ciudad"],
                d["rating"],
                anio_o_fecha,
            )
        )
    return maratones


def construir_arbol_categorias():
    arbol = ArbolGeneral()
    arbol.insertar_raiz("Eventos de Running")

    calle = arbol.agregar_hijo(arbol.raiz, "Calle")
    trail = arbol.agregar_hijo(arbol.raiz, "Trail / Montaña")

    arbol.agregar_hijo(calle, "10K")
    arbol.agregar_hijo(calle, "21K")
    arbol.agregar_hijo(calle, "42K")

    arbol.agregar_hijo(trail, "Ultra Trail")
    arbol.agregar_hijo(trail, "Trail Corto")

    return arbol


def mostrar_menu():
    print("\n" + "=" * 55)
    print("   CORRER MÁS - SISTEMA DE RECOMENDACIONES")
    print("=" * 55)
    print(" --- BÚSQUEDAS Y JERARQUÍAS ---")
    print("1. Buscar maratón (Árbol BST)")
    print("2. Buscar maratón balanceada (Árbol AVL)")
    print("3. Explorar categorías de eventos (Árbol General)")
    print("\n --- PRIORIDADES Y REDES ---")
    print("4. Ver Top de Mejores Maratones (Estructura Heap)")
    print("5. Explorar red por cercanía (Grafo BFS)")
    print("6. Explorar red en profundidad (Grafo DFS)")
    print("\n --- OPTIMIZACIÓN ---")
    print("7. Calcular ruta óptima de entrenamiento (Dijkstra)")
    print("\n --- GESTIÓN BÁSICA ---")
    print("8. Listar todas las maratones")
    print("9. Filtrar maratones por distancia")
    print("0. Salir")
    print("-" * 55)


def buscar_bst(arbol_bst):
    criterio = input("Ingrese nombre o ciudad a buscar (BST): ").strip()
    criterio_norm = normalizar(criterio)
    encontrado = False
    
    print(f"\n--- Resultados de búsqueda BST para '{criterio}' ---")
    for m in arbol_bst.inorder():
        if criterio_norm in normalizar(m.nombre) or criterio_norm in normalizar(m.ciudad):
            print(f" -> {m}")
            encontrado = True
            
    if not encontrado:
        print("❌ No se encontró ninguna maratón con ese criterio.")


def buscar_avl(arbol_avl):
    criterio = input("Ingrese nombre o ciudad a buscar (AVL): ").strip()
    criterio_norm = normalizar(criterio)
    encontrado = False
    
    print(f"\n--- Resultados de búsqueda AVL para '{criterio}' ---")
    for m in arbol_avl.inorder():
        if criterio_norm in normalizar(m.nombre) or criterio_norm in normalizar(m.ciudad):
            print(f" -> {m}")
            encontrado = True
            
    if not encontrado:
        print("❌ No se encontró ninguna maratón con ese criterio.")


def explorar_categorias(arbol_cat):
    print("\n--- Categorías del Dominio (Recorrido BFS) ---")
    for cat in arbol_cat.amplitud():
        print(f" 📌 {cat}")


def mostrar_top_heap(maratones):
    heap = MaxHeapMaratones()
    for m in maratones:
        heap.insertar(m)
    
    print("\n--- TOP 5 MEJORES MARATONES (Estructura Heap) ---")
    for i in range(1, min(6, len(maratones) + 1)):
        mejor = heap.extraer_maximo()
        if mejor:
            print(f"  #{i} -> {mejor}")


def explorar_grafo_bfs(maratones):
    if not maratones:
        print("No hay maratones cargadas.")
        return
    grafo = GrafoBFS()
    for i in range(len(maratones) - 1):
        grafo.agregar_arista(maratones[i].nombre, maratones[i+1].nombre)
    origen = maratones[0].nombre
    print(f"\n--- Recorrido de Red en Amplitud (BFS) desde: {origen} ---")
    for paso, nodo in enumerate(grafo.bfs(origen)[:10], 1):
        print(f"  {paso}. {nodo}")


def explorar_grafo_dfs(maratones):
    if not maratones:
        print("No hay maratones cargadas.")
        return
    grafo = GrafoDFS()
    for i in range(len(maratones) - 1):
        grafo.agregar_arista(maratones[i].nombre, maratones[i+1].nombre)
    origen = maratones[0].nombre
    print(f"\n--- Recorrido de Red en Profundidad (DFS) desde: {origen} ---")
    for paso, nodo in enumerate(grafo.dfs(origen)[:10], 1):
        print(f"  {paso}. {nodo}")


def calcular_camino_minimo_dijkstra():
    print("\n--- CAMINO MÍNIMO Y OPTIMIZACIÓN (DIJKSTRA) ---")
    red = GrafoDijkstra()
    red.agregar_arista("Circuito_Costanera", "Parque_Sur", 2.5)
    red.agregar_arista("Circuito_Costanera", "Plaza_Central", 1.8)
    red.agregar_arista("Parque_Sur", "Pista_Atletismo", 3.0)
    red.agregar_arista("Plaza_Central", "Pista_Atletismo", 1.2)
    
    origen = "Circuito_Costanera"
    destino = "Pista_Atletismo"
    camino, costo = red.obtener_camino_minimo(origen, destino)
    
    print(f"Ruta óptima desde '{origen}' hasta '{destino}':")
    print(" -> ".join(camino))
    print(f"Costo / Distancia total acumulada: {costo} km")


def listar(maratones):
    print("\n--- Listado Completo de Maratones ---")
    for i, m in enumerate(maratones, 1):
        print(f"{i}. {m}")


def filtrar(maratones):
    entrada = input("Distancia a filtrar (ej: 10k, 21k, 42k, Ultra Trail, Trail Corto): ").strip()
    if not entrada:
        print("❌ Debe ingresar una distancia.")
        return

    entrada_norm = normalizar(entrada)
    if entrada_norm.isdigit():
        objetivo = f"{entrada_norm}k"
    else:
        objetivo = entrada_norm

    print(f"\n--- Maratones filtradas para '{entrada}' ---")
    encontradas = False
    for m in maratones:
        dist_norm = normalizar(m.distancia)
        if dist_norm == objetivo or objetivo in dist_norm:
            print(f" -> {m}")
            encontradas = True

    if not encontradas:
        print(f"❌ No se encontraron maratones para la distancia '{entrada}'.")


def main():
    maratones = cargar_datos()

    arbol_bst = ArbolBST()
    for m in maratones:
        arbol_bst.insertar(m, clave=lambda e: e.nombre.lower())

    arbol_avl = AVL()
    for m in maratones:
        arbol_avl.insertar(m, clave=lambda e: e.nombre.lower())

    arbol_categorias = construir_arbol_categorias()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            buscar_bst(arbol_bst)
        elif opcion == "2":
            buscar_avl(arbol_avl)
        elif opcion == "3":
            explorar_categorias(arbol_categorias)
        elif opcion == "4":
            mostrar_top_heap(maratones)
        elif opcion == "5":
            explorar_grafo_bfs(maratones)
        elif opcion == "6":
            explorar_grafo_dfs(maratones)
        elif opcion == "7":
            calcular_camino_minimo_dijkstra()
        elif opcion == "8":
            listar(maratones)
        elif opcion == "9":
            filtrar(maratones)
        elif opcion == "0":
            print("\n¡Gracias por utilizar CORRER MÁS!")
            break
        else:
            print("❌ Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()