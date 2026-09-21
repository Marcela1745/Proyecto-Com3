from TP01modeloMaraton import Maraton
import json
from estructuras.arbolbinario import ArbolBST

def cargar_datos():
    with open("Maraton.json", "r", encoding="utf-8") as f:
        datos = json.load(f)
    maratones = []
    for d in datos:
        maratones.append(Maraton(d["nombre"], d["distancia"], d["ciudad"], d["rating"], d["anio"]))
    return maratones

def mostrar_menu():
    print("=" * 40)
    print(" SISTEMA DE RECOMENDACIONES DE MARATONES")
    print("=" * 40)
    print("1. Buscar maratón")
    print("2. Listar maratones")
    print("3. Filtrar por distancia")
    print("0. Salir")
    print("-" * 40)

def buscar(arbol):
    nombre = input("Maratón o ciudad a buscar: ")
    encontrado=False
    for m in arbol.inorder():
        if nombre.lower() in m.nombre.lower() or nombre.lower() in m.ciudad.lower():
            print(m)
            encontrado=True
            
    if not encontrado:
        print("No se encontro.")
        
    print("Fin de resultados.")

def listar(maratones):
    for i, m in enumerate(maratones, 1):
        print(f"{i}. {m}")

def filtrar(maratones):
    distancia = input("Distancia a filtrar (ej: 10k, 21k, 42k): ")
    for m in maratones:
        if distancia.lower() in m.distancia.lower():
            print(m)

def main():
    maratones = cargar_datos()
    arbol = ArbolBST()
    for m in maratones:
        arbol.insertar(m, clave=lambda e: e.nombre.lower())
    while True:
        mostrar_menu()
        opcion = input("Opción: ")
        if opcion == "1":
            buscar(arbol)
        elif opcion == "2":
            listar(maratones)
        elif opcion == "3":
            filtrar(maratones)
        elif opcion == "0":
            print("¡Hasta luego!")
            break

if __name__ == "__main__":
    main()