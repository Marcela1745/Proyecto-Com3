class Maraton:
    def __init__(self, nombre, distancia, ciudad, rating, fecha):
        self.nombre = nombre
        self.distancia = distancia
        self.ciudad = ciudad
        self.rating = rating
        self.fecha = fecha

    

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
        return self._fecha

def __str__(self):
        return f"{self.nombre} ({self.distancia}) - {self.ciudad} | Fecha: {self.fecha} | Rating: ⭐ {self.rating}"
    