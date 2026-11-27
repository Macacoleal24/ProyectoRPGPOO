from arma import Arma
from objeto import Objeto
from personaje import Personaje
from heroes import Guerrero, Mago
from combate import Combate

print("Elige tu clase:")
print("1. Guerrero (120 de vida)")
print("2. Mago (80 de vida, Bola de fuego)")
eleccion = input("Opción: ")

if eleccion == "2":
    heroe = Mago("Merlín", Arma("Bastón de roble", 23))
else:
    heroe = Guerrero("Link", Arma("Espada de hierro", 28))

heroe.inventario.agregar(Objeto("Poción pequeña", 20))
heroe.inventario.agregar(Objeto("Poción grande", 40))

lobo = Personaje("Lobo", 50, Arma("Garras", 20))

Combate(heroe, lobo).iniciar()