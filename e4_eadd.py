# EADD
# EJERCICIO 4

import pyfiglet
from colorama import init, Fore, Style

init()

titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.MAGENTA + "")


# Creacion de la clase calculadora con sus atributos
class Calculadora():
    def __init__(self, num1, num2):
        self._num1 = num1
        self._num2 = num2
# Este metodo sumas dos valores por medio de variables que la almacenan y otra variable que almacena el resultado
    def suma(self):
        resultado = self._num1 + self._num2
        print(f"El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")
# Este metodo resta dos valores por medio de variables que la almacenan y otra variable que almacena el resultado
    def resta(self):
        resultado = self._num1 - self._num2
        print(f"El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")
# Este metodo division dos valores por medio de variables que la almacenan y otra variable que almacena el resultado
    def division(self):
        resultado = self._num1 // self._num2
        print(f"El resultado de la division es: {self._num1} // {self._num2} = {resultado}")
# Este metodo multiplica dos valores por medio de variables que la almacenan y otra variable que almacena el resultado
    def multiplicacion(self):
        resultado = self._num1 * self._num2
        print(f"El resultado de la multiplicacion es: {self._num1} * {self._num2} = {resultado}")


# Crear objetos y realizar operaciones
operacion = Calculadora(12, 6)
operacion.suma()

operacion = Calculadora(22, 2)
operacion.resta()

operacion = Calculadora(30, 3)
operacion.division()

operacion = Calculadora(18, 4)
operacion.multiplicacion()