"""
arbol_general.py — Árbol General (N-ario)

Un árbol general donde cada nodo puede tener cualquier cantidad de hijos.
Se usa para representar jerarquías del dominio (categorías, disciplinas, etc.).

Uso:
    from estructuras.arbol_general import NodoGeneral, ArbolGeneral

    arbol = ArbolGeneral()
    arbol.insertar_raiz("Eventos de Running")
    nodo_cat = arbol.agregar_hijo(arbol.raiz, "Calle")
    arbol.agregar_hijo(nodo_cat, "10K")
    arbol.agregar_hijo(nodo_cat, "Media Maratón (21K)")
"""


class NodoGeneral:
    """Nodo de un árbol general: tiene un dato y una lista de hijos."""

    def __init__(self, dato):
        self.dato = dato
        self.hijos = []

    def __repr__(self):
        return f"Nodo({self.dato})"


class ArbolGeneral:
    """Árbol General (n-ario). Cada nodo puede tener 0 o más hijos.

    Se usa para representar jerarquías naturales del dominio, como:
    Eventos de Running → Calle → 10K, Media Maratón (21K), Maratón (42K)
                      → Trail / Montaña → Trail Corto, Ultra Trail
                      → Pista / Nocturnas → Night Run
    """

    def __init__(self):
        self.raiz = None

    # ==================== INSERCIÓN ====================

    def insertar_raiz(self, dato):
        """Crea el nodo raíz del árbol."""
        self.raiz = NodoGeneral(dato)
        return self.raiz

    def agregar_hijo(self, nodo_padre, dato):
        """Agrega un hijo al nodo padre y retorna el nuevo nodo creado."""
        if nodo_padre is None and self.raiz is None:
            raise ValueError("El árbol no tiene raíz. Use insertar_raiz primero.")

        nuevo_nodo = NodoGeneral(dato)
        nodo_padre.hijos.append(nuevo_nodo)
        return nuevo_nodo

    def buscar(self, valor):
        """Busca un nodo cuyo dato == valor en todo el árbol (búsqueda en amplitud).

        Devuelve el nodo o None si no existe.
        """
        if self.raiz is None:
            return None

        cola = [self.raiz]
        while cola:
            actual = cola.pop(0)
            if actual.dato == valor:
                return actual
            cola.extend(actual.hijos)
        return None

    def buscar_recursivo(self, valor, nodo=None):
        """Busca un nodo por profundidad (DFS). Devuelve el nodo o None."""
        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            return None
        if nodo.dato == valor:
            return nodo
        for hijo in nodo.hijos:
            resultado = self.buscar_recursivo(valor, hijo)
            if resultado is not None:
                return resultado
        return None

    # ==================== RECORRIDOS ====================

    def amplitud(self):
        """Recorrido en amplitud (BFS): nivel por nivel, de arriba hacia abajo.

        Devuelve una lista con los datos en orden de nivel.
        """
        if self.raiz is None:
            return []

        resultado = []
        cola = [self.raiz]
        while cola:
            actual = cola.pop(0)
            resultado.append(actual.dato)
            cola.extend(actual.hijos)
        return resultado

    def profundidad_preorder(self, nodo=None, resultado=None):
        """Recorrido en profundidad preorder (DFS): nodo → hijos de izquierda a derecha.

        Devuelve una lista con los datos en preorder.
        """
        if nodo is None:
            nodo = self.raiz
        if resultado is None:
            resultado = []
        if nodo is None:
            return resultado

        resultado.append(nodo.dato)
        for hijo in nodo.hijos:
            self.profundidad_preorder(hijo, resultado)
        return resultado

    def profundidad_postorder(self, nodo=None, resultado=None):
        """Recorrido en profundidad postorder (DFS): hijos → nodo.

        Devuelve una lista con los datos en postorder.
        """
        if nodo is None:
            nodo = self.raiz
        if resultado is None:
            resultado = []
        if nodo is None:
            return resultado

        for hijo in nodo.hijos:
            self.profundidad_postorder(hijo, resultado)
        resultado.append(nodo.dato)
        return resultado

    # ==================== INFORMACIÓN ====================

    def altura(self, nodo=None):
        """Altura máxima del árbol (o del subárbol dado)."""
        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            return 0
        if not nodo.hijos:
            return 1
        return 1 + max(self.altura(hijo) for hijo in nodo.hijos)

    def cantidad_nodos(self, nodo=None):
        """Cantidad total de nodos en el árbol (o subárbol)."""
        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            return 0
        return 1 + sum(self.cantidad_nodos(hijo) for hijo in nodo.hijos)

    def es_vacio(self):
        return self.raiz is None

    # ==================== UTILIDADES ====================

    def listar_hijos(self, nodo):
        """Retorna los datos de los hijos directos de un nodo."""
        return [hijo.dato for hijo in nodo.hijos]

    def obtener_niveles(self):
        """Retorna los datos organizados por nivel.

        Devuelve una lista de listas: [[raíz], [hijos_de_raíz], [nietos], ...]
        """
        if self.raiz is None:
            return []

        niveles = []
        nivel_actual = [self.raiz]
        while nivel_actual:
            niveles.append([n.dato for n in nivel_actual])
            siguiente = []
            for nodo in nivel_actual:
                siguiente.extend(nodo.hijos)
            nivel_actual = siguiente
        return niveles

    def __repr__(self):
        if self.raiz is None:
            return "Árbol General vacío"
        return f"Árbol General (raíz: {self.raiz.dato}, altura: {self.altura()})"


# ==================== EJEMPLO DE USO ====================

if __name__ == "__main__":
    # Crear un árbol de categorías de eventos de running
    arbol = ArbolGeneral()
    arbol.insertar_raiz("Eventos de Running")

    calle = arbol.agregar_hijo(arbol.raiz, "Calle")
    trail = arbol.agregar_hijo(arbol.raiz, "Trail / Montaña")
    pista = arbol.agregar_hijo(arbol.raiz, "Pista / Nocturnas")

    arbol.agregar_hijo(calle, "10K / Recreativas")
    arbol.agregar_hijo(calle, "Media Maratón (21K)")
    arbol.agregar_hijo(calle, "Maratón Completa (42K)")

    arbol.agregar_hijo(trail, "Trail Corto (<15K)")
    arbol.agregar_hijo(trail, "Ultra Trail (>50K)")

    arbol.agregar_hijo(pista, "Night Run")
    arbol.agregar_hijo(pista, "Carreras de Postas")

    print("=== Árbol General de Categorías de Running ===")
    print("Raíz:", arbol.raiz.dato)
    print("Altura:", arbol.altura())
    print("Cantidad de nodos:", arbol.cantidad_nodos())
    print()

    print("--- Recorrido en amplitud ---")
    print(arbol.amplitud())
    print()

    print("--- Recorrido en profundidad (preorder) ---")
    print(arbol.profundidad_preorder())
    print()

    print("--- Recorrido en profundidad (postorder) ---")
    print(arbol.profundidad_postorder())
    print()

    print("--- Niveles ---")
    for i, nivel in enumerate(arbol.obtener_niveles()):
        print(f"  Nivel {i}: {nivel}")
    print()

    print("--- Hijos de 'Calle' ---")
    nodo_calle = arbol.buscar("Calle")
    if nodo_calle:
        print(arbol.listar_hijos(nodo_calle))

    print()
    print("--- Buscar 'Media Maratón (21K)' ---")
    resultado = arbol.buscar("Media Maratón (21K)")
    print("Encontrado:", resultado)