class MaxHeapMaratones:
    """Heap (Montón Binario Máximo) para organizar y priorizar maratones por rating."""

    def __init__(self):
        # Lista interna que representa el árbol binario casi completo
        self.elementos = []

    # ---------- MÉTODOS AUXILIARES DE NAVEGACIÓN ----------
    def _padre(self, i):
        return (i - 1) // 2

    def _hijo_izquierdo(self, i):
        return 2 * i + 1

    def _hijo_derecho(self, i):
        return 2 * i + 2

    # ---------- INSERTAR ----------
    def insertar(self, maraton):
        """Inserta una maratón manteniendo la propiedad de Max-Heap según su rating."""
        self.elementos.append(maraton)
        self._flotar(len(self.elementos) - 1)

    def _flotar(self, i):
        """Sube el elemento si su rating es mayor que el de su padre."""
        while i > 0:
            padre = self._padre(i)
            if self.elementos[i].rating > self.elementos[padre].rating:
                # Intercambiamos posiciones (swap)
                self.elementos[i], self.elementos[padre] = self.elementos[padre], self.elementos[i]
                i = padre
            else:
                break

    # ---------- EXTRAER MÁXIMO ----------
    def extraer_maximo(self):
        """Extrae y devuelve la maratón con mayor rating (la raíz del heap)."""
        if len(self.elementos) == 0:
            return None
        if len(self.elementos) == 1:
            return self.elementos.pop()

        raiz = self.elementos[0]
        # Movemos el último elemento a la raíz y reestructuramos
        self.elementos[0] = self.elementos.pop()
        self._hundir(0)
        return raiz

    def _hundir(self, i):
        """Baja el elemento raíz si es menor que sus hijos para reacomodar el heap."""
        mayor = i
        izq = self._hijo_izquierdo(i)
        der = self._hijo_derecho(i)
        n = len(self.elementos)

        if izq < n and self.elementos[izq].rating > self.elementos[mayor].rating:
            mayor = izq
        if der < n and self.elementos[der].rating > self.elementos[mayor].rating:
            mayor = der

        if mayor != i:
            self.elementos[i], self.elementos[mayor] = self.elementos[mayor], self.elementos[i]
            self._hundir(mayor)

    # ---------- VER TOPE ----------
    def ver_tope(self):
        """Devuelve la maratón con mayor rating sin eliminarla."""
        return self.elementos[0] if self.elementos else None 