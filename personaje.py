from inventario import Inventario


class Personaje:
    def __init__(self, nombre, vida, arma):
        self.nombre = nombre
        self.__vida = vida          # privada: nadie la toca desde fuera
        self.vida_maxima = vida
        self.arma = arma
        self.inventario = Inventario()

    def consultar_vida(self):
        return self.__vida

    def atacar(self):
        daño = self.arma.usar()
        print(f"{self.nombre} causa {daño} de daño")
        return daño

    def recibir_daño(self, cantidad):
        if cantidad < 0:
            return
        self.__vida = max(0, self.__vida - cantidad)
        print(f"{self.nombre} recibe {cantidad} de daño. Vida: {self.__vida}")

    def curar(self, cantidad):
        if cantidad < 0:
            return
        self.__vida = min(self.vida_maxima, self.__vida + cantidad)
        print(f"{self.nombre} se cura. Vida: {self.__vida}/{self.vida_maxima}")

    def esta_vivo(self):
        return self.__vida > 0