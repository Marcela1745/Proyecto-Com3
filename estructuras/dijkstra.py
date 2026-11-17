# ==========================================================
# ALGORITMO DE DIJKSTRA (Camino Mínimo)
# Proyecto: Sistema de Recomendaciones de Running
# ==========================================================

import heapq

class GrafoDijkstra:
    def __init__(self):
        # Diccionario de adyacencias: cada vértice apunta a una lista de tuplas (vecino, peso)
        self.adjacencias = {}

    def agregar_vertice(self, vertice):
        if vertice not in self.adjacencias:
            self.adjacencias[vertice] = []

    def agregar_arista(self, origen, destino, peso):
        # Aseguramos que existan los vértices
        self.agregar_vertice(origen)
        self.agregar_vertice(destino)
        # Grafo no dirigido con pesos (ej: distancia en km o costo de dificultad)
        self.adjacencias[origen].append((destino, peso))
        self.adjacencias[destino].append((origen, peso))

    def dijkstra(self, origen):
        """
        Calcula la distancia mínima desde un nodo origen a todos los demás
        utilizando una cola de prioridad (heapq) para optimizar la búsqueda.
        """
        # Inicializamos las distancias con infinito
        distancias = {vertice: float('inf') for vertice in self.adjacencias}
        distancias[origen] = 0
        
        # Cola de prioridad que almacena tuplas de (distancia_acumulada, vertice)
        heap = [(0, origen)]
        
        # Diccionario para reconstruir el camino
        padres = {origen: None}
        
        while heap:
            distancia_actual, actual = heapq.heappop(heap)
            
            # Si la distancia actual es mayor a la registrada, omitimos
            if distancia_actual > distancias[actual]:
                continue
                
            # Recorremos los vecinos y los pesos de las aristas
            for vecino, peso in self.adjacencias.get(actual, []):
                distancia_nueva = distancia_actual + peso
                
                # Si encontramos un camino más corto hacia el vecino
                if distancia_nueva < distancias[vecino]:
                    distancias[vecino] = distancia_nueva
                    padres[vecino] = actual
                    heapq.heappush(heap, (distancia_nueva, vecino))
                    
        return distancias, padres

    def obtener_camino_minimo(self, origen, destino):
        """
        Retorna la secuencia exacta de nodos del camino óptimo y su costo total.
        """
        distancias, padres = self.dijkstra(origen)
        
        if destino not in distancias or distancias[destino] == float('inf'):
            return [], float('inf')
            
        camino = []
        actual = destino
        while actual is not None:
            camino.insert(0, actual)
            actual = padres.get(actual)
            
        return camino, distancias[destino]


# ==========================================================
# EJEMPLO DE PRUEBA APLICADO AL SISTEMA DE RUNNING
# ==========================================================
if __name__ == "__main__":
    red_running = GrafoDijkstra()
    
    # Agregamos circuitos con sus pesos (ej: distancia en kilómetros entre puntos)
    red_running.agregar_arista("Circuito_Costanera", "Parque_Sur", 2.5)
    red_running.agregar_arista("Circuito_Costanera", "Plaza_Central", 1.8)
    red_running.agregar_arista("Parque_Sur", "Pista_Atletismo", 3.0)
    red_running.agregar_arista("Plaza_Central", "Pista_Atletismo", 1.2)
    
    origen = "Circuito_Costanera"
    destino = "Pista_Atletismo"
    
    camino, costo_total = red_running.obtener_camino_minimo(origen, destino)
    
    print(f"--- CAMINO MÓMINO (DIJKSTRA) ---")
    print(f"Ruta óptima desde '{origen}' hasta '{destino}':")
    print(" -> ".join(camino))
    print(f"Costo / Distancia total: {costo_total} km")