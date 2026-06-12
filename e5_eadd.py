# EADD
# EJERCICIO 5
import pyfiglet
from colorama import init, Fore, Style

init()

titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.MAGENTA + "")
# Clase fabrica que almacena sus atributos
class Fabrica():

    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio
# Clase Moto que hereda de la clase Fabrica 
# en donde almacena la cantidad de llantas, color y precio
class Moto(Fabrica):

    def cantidad(self):
        print("✅La cantidad de llantas: {}\n🌈El color es: {}\n💰El precio es: {}".format(
            self._llantas, self._color, self._precio))
# Clase Carro que hereda de la clase Fabrica
# en donde almacena la cantidad de llantas, color y precio
class Carro(Fabrica):
# En este metodo se almacenan los datos de los atributos
    def cantidad(self):
        print("✅La cantidad de llantas: {}\n🌈El color es: {}\n💰El precio es: {}".format(
            self._llantas, self._color, self._precio))
# Imprime los datos de los atributos de las clase Moto y Carro
print("OBJETO = moto")
moto = Moto(llantas=2, color="Gris", precio="Q.200")
moto.cantidad()

print("OBJETO = carro")
carro = Carro(llantas=5, color="Rojo", precio="Q.700")
carro.cantidad()