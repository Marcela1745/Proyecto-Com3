# ==========================================================
# PARTE 1: RECORRIDO DFS (Búsqueda en Profundidad)
# Sistema de Recomendaciones de Running
# ==========================================================

class GrafoDFS:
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

    def dfs(self, origen):
        """
        Realiza un recorrido en profundidad (DFS) utilizando una pila.
        """
        visitados = set()
        pila = []
        resultado_dfs = []
        
        pila.append(origen)
        
        while len(pila) > 0:
            vertice_actual = pila.pop()
            
            if vertice_actual not in visitados:
                visitados.add(vertice_actual)
                resultado_dfs.append(vertice_actual)
                
                # Recorremos los adyacentes
                for vecino in self.adjacencias.get(vertice_actual, []):
                    if vecino not in visitados:
                        pila.append(vecino)
                        
        return resultado_dfs

# --- Ejemplo de uso de DFS ---
if __name__ == "__main__":
    grafo_d = GrafoDFS()
    grafo_d.agregar_arista("Circuito_Costanera", "Parque_Sur")
    grafo_d.agregar_arista("Circuito_Costanera", "Plaza_Central")
    grafo_d.agregar_arista("Parque_Sur", "Pista_Atletismo")
    
    print("Recorrido DFS:", grafo_d.dfs("Circuito_Costanera"))