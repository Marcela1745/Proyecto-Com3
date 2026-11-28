import json
import random


def crear_muestra_prueba(total=100000, archivo_prueba="prueba_carga_100k.json"):
    """Modelo de prueba aislado para simular carga masiva sin tocar el proyecto."""
    base_muestra = [
        {"nombre": "Maratón Internacional de Buenos Aires", "distancia": "42k", "ciudad": "CABA", "rating": 4.9, "anio": 2026},
        {"nombre": "21K de Córdoba", "distancia": "21k", "ciudad": "Córdoba", "rating": 4.6, "anio": 2026},
        {"nombre": "Ultra Trail Bariloche", "distancia": "50k", "ciudad": "Bariloche", "rating": 4.9, "anio": 2026},
    ]

    datos_prueba = []
    for i in range(1, total + 1):
        semilla = random.choice(base_muestra)
        datos_prueba.append({
            "nombre": f"{semilla['nombre']} (Prueba {i})",
            "distancia": semilla["distancia"],
            "ciudad": semilla["ciudad"],
            "rating": semilla["rating"],
            "anio": semilla["anio"],
        })

    with open(archivo_prueba, "w", encoding="utf-8") as f:
        json.dump(datos_prueba, f, ensure_ascii=False)

    return archivo_prueba


if __name__ == "__main__":
    salida = crear_muestra_prueba(100000)
    print(f"Modelo de prueba generado en: {salida}")
    