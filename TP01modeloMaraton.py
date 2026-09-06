class Maraton:
    def __init__(self, nombre, distancia, ciudad, rating, anio):
        self._nombre = nombre
        self._distancia = distancia  # Ej: "10k", "21k", "42k"
        self._ciudad = ciudad
        self._rating = rating
        self._anio = anio

    @property
    def nombre(self):
        return self._nombre

    @property
    def distancia(self):
        return self._distancia

    @property
    def ciudad(self):
        return self._ciudad

    @property
    def rating(self):
        return self._rating

    @property
    def anio(self):
        return self._anio

    def __repr__(self):
        return f"{self._nombre} [{self._distancia}] - {self._ciudad} ({self._anio}) ⭐{self._rating}"
    