class Maraton:
    def __init__(self, nombre, distancia, ciudad, rating, fecha):
        self._nombre = nombre
        self._distancia = distancia
        self._ciudad = ciudad
        self._rating = rating
        self._fecha = fecha

    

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
        return f"{self.nombre} ({self.distancia}) - {self.ciudad} | Fecha: {self._fecha} | Rating: ⭐ {self.rating}"
    
    
    