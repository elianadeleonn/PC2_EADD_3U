# EADD
# EJERCICIO 1

import pyfiglet
from colorama import init, Fore, Style

init()

titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.MAGENTA + "")

class Estudiante:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def imprimir(self):
        print(f"Nombre: {self.nombre}")
        print(f"Nota: {self.nota}")

    def resultados(self):
        if self.nota >= 60:
            print("✅Has aprobado")
        else:
            print("❌Has reprobado")


# Crear objeto estudiante
estudiante1 = Estudiante("Eliana", 60)

# Mostrar información
estudiante1.imprimir()

# Mostrar resultado
estudiante1.resultados()