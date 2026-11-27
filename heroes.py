from personaje import Personaje


class Guerrero(Personaje):
    def __init__(self, nombre, arma):
        super().__init__(nombre, 120, arma)

    def habilidad(self):
        print(f"{self.nombre} usa Golpe brutal")
        return self.arma.daño + 10


class Mago(Personaje):
    def __init__(self, nombre, arma):
        super().__init__(nombre, 80, arma)
        self.mana = 30

    def habilidad(self):
        if self.mana < 10:
            print(f"{self.nombre} no tiene maná. Ataque normal.")
            return self.atacar()
        self.mana -= 10
        print(f"{self.nombre} lanza Bola de fuego. Maná: {self.mana}")
        return 25