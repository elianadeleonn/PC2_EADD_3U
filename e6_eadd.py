# EADD
# EJERCICIO 6

import pyfiglet
from colorama import init, Fore, Style

init()

titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")

# Clase principal Marino
class Marino():
    def hablar(self):
        print("🪸 Hola soy un animal marino")

# Clase Pulpo
class Pulpo(Marino):
    def hablar(self):
        print("🐙 Hola soy un pulpo")

# Clase Foca
class Foca():
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(self.mensaje)

# Instancias
marino = Marino()
marino.hablar()

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar("🦭Hola soy una foca")