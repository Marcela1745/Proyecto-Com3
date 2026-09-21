import json
from TP01modeloMaraton import Maraton
from estructuras.arbolbinario import ArbolBST

def cargar_datos():
    with open("Maraton.json", "r", encoding="utf-8") as f:
        datos = json.load(f)
    maratones = []
    for d in datos:
        maratones.append(Maraton(d["nombre"], d["distancia"], d["ciudad"], d["rating"], d["anio"]))
    return maratones

def main():
    arbol = ArbolBST()
    
    # Cargamos las maratones desde el JSON en lugar de la lista 'Elemento'
    datos = cargar_datos()

    # Insertamos las maratones para que se ordenen por nombre
    for d in datos:
        arbol.insertar(d, clave=lambda e: e.nombre.lower())

    print("Altura del árbol:", arbol.altura())

    print("\n--- inorder (ordenado alfabéticamente) ---")
    for e in arbol.inorder():
        print(" ", e)

    print("\n--- preorder ---")
    for e in arbol.preorder():
        print(" ", e.nombre)

    print("\n--- postorder ---")
    for e in arbol.postorder():
        print(" ", e.nombre)

    print("\n--- búsquedas ---")
    # Prueba 1: Búsqueda de una maratón que existe (puedes ajustar el texto según tu JSON)
    encontrado = arbol.buscar("maratón de buenos aires", clave=lambda e: e.nombre.lower())
    print("Buscar 'maratón de buenos aires':", encontrado)

    # Prueba 2: Búsqueda de una maratón que NO existe
    no_encontrado = arbol.buscar("zzz", clave=lambda e: e.nombre.lower())
    print("Buscar 'zzz':", no_encontrado)

if __name__ == "__main__":
    main()