class GrafoBFS:
    def __init__(self):
        self.adjacencias = {}

    def agregar_vertice(self, vertice):
        if vertice not in self.adjacencias:
            self.adjacencias[vertice] = []

    def agregar_arista(self, origen, destino):
        self.agregar_vertice(origen)
        self.agregar_vertice(destino)
        if destino not in self.adjacencias[origen]:
            self.adjacencias[origen].append(destino)
        if origen not in self.adjacencias[destino]:
            self.adjacencias[destino].append(origen)

    def bfs(self, origen):
        visitados = set()
        cola = []
        resultado_bfs = []
        
        visitados.add(origen)
        cola.append(origen)
        
        while len(cola) > 0:
            vertice_actual = cola.pop(0)
            resultado_bfs.append(vertice_actual)
            
            for vecino in self.adjacencias.get(vertice_actual, []):
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
                    
        return resultado_bfs
    
    # --- Ejemplo de uso de BFS ---
if __name__ == "__main__":
    grafo_b = GrafoBFS()
    grafo_b.agregar_arista("Circuito_Costanera", "Parque_Sur")
    grafo_b.agregar_arista("Circuito_Costanera", "Plaza_Central")
    grafo_b.agregar_arista("Parque_Sur", "Pista_Atletismo")
    
    print("Recorrido BFS:", grafo_b.bfs("Circuito_Costanera"))