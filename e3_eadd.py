# EADD
# Definición de la clase Persona
# EJERCICIO 2
import pyfiglet
from colorama import init, Fore, Style

init()

titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.MAGENTA + "")

class Persona:
    def __init__(self, n, e):
        self.nombre = n
        self.edad = e

    def cumpleaños(self):
        self.edad += 1


# Crear objeto Persona
p = Persona(
    input("✏️Ingrese nombre: "),
    int(input("✏️Ingrese edad: "))
)

# Llama dos veces al método cumpleaños para sumar 2 años
p.cumpleaños()
p.cumpleaños()

# Muestra el resultado
print(f"{p.nombre} cumple {p.edad} años")