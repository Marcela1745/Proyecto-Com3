import json
from TP01modeloMaraton import Maraton
from estructuras.arbol_general import ArbolGeneral
from estructuras.avl import AVL


def cargar_datos():
    with open("Maraton.json", "r", encoding="utf-8") as f:
        datos = json.load(f)
    maratones = []
    for d in datos:
        maratones.append(
            Maraton(d["nombre"], d["distancia"], d["ciudad"], d["rating"], d["anio"])
        )
    return maratones


def construir_arbol_categorias():
    """Crea la jerarquía de categorías usando tu ArbolGeneral exactamente como está."""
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
    print("=" * 40)
    print(" SISTEMA DE RECOMENDACIONES DE MARATONES")
    print("=" * 40)
    print("1. Buscar maratón (AVL)")
    print("2. Explorar categorías (Árbol General)")
    print("3. Listar todas las maratones")
    print("4. Filtrar por distancia")
    print("0. Salir")
    print("-" * 40)


def buscar(arbol_avl):
    """Búsqueda utilizando el recorrido inorder de tu AVL."""
    nombre = input("Maratón o ciudad a buscar: ").strip().lower()
    encontrado = False

    for m in arbol_avl.inorder():
        if nombre in m.nombre.lower() or nombre in m.ciudad.lower():
            print(m)
            encontrado = True

    if not encontrado:
        print("No se encontró.")

    print("Fin de resultados.")


def explorar_categorias(arbol_cat):
    """Recorrido en amplitud usando el método amplitud() de tu ArbolGeneral."""
    print("\n--- Categorías del Dominio (Recorrido BFS) ---")
    for cat in arbol_cat.amplitud():
        print(f" 📌 {cat}")


def listar(maratones):
    for i, m in enumerate(maratones, 1):
        print(f"{i}. {m}")


def filtrar(maratones):
    distancia = input("Distancia a filtrar (ej: 10k, 21k, 42k): ").strip()
    for m in maratones:
        if distancia.lower() in m.distancia.lower():
            print(m)


def main():
    maratones = cargar_datos()

    # Arbol AVL
    avl = AVL()
    for m in maratones:
        avl.insertar(m, clave=lambda e: e.nombre.lower())

    #  ArbolGeneral 
    arbol_categorias = construir_arbol_categorias()

    while True:
        mostrar_menu()
        opcion = input("Opción: ").strip()

        if opcion == "1":
            buscar(avl)
        elif opcion == "2":
            explorar_categorias(arbol_categorias)
        elif opcion == "3":
            listar(maratones)
        elif opcion == "4":
            filtrar(maratones)
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()