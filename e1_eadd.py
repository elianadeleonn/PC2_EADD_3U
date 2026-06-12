# EADD
# Crear una clase alumno con nombre y promedio en Python
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Eliana de Leon")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")

# se define la clase llamada alumno
class Alumno: 
 # Metodo constructor que se ejecuta automáticamente al crear un nuevo objeto
    def __init__(self, nombre, promedio):
    # se crea un atributo llamado 'nombre' y se le asigna el valor recibido
        self.nombre = nombre
    # Se crea un atributo llamado 'promedio' y se le asigna el valor recibido por parámetro
        self.promedio = promedio
    
    # Método para obtener el nombre del alumno (getter)
    def obtener_nombre(self):
        return self.nombre # devuelve el nombre almacenado en el atributo
    
    # Método para obtener el promedio del alumno (getter)
    def obtener_promedio(self):
        return self.promedio
         # devuelve el promedio almacenado
 
    # Método para modificar el promedio del alumno (setter)
    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio  
    
    # seactualiza el valor del atributo 'promedio'
nombre_ingresado =(input("✏️Ingrese el nombre del alumno"))
    # se solicita al usuario que ingrese el promedio del alumno, convirtiendolo a float
promedio_ingresado = float(input("✏️Ingrese el promedio del alumno: "))

    # se crea un objeto de la clase Alumno con los datos ingresados por el usuario
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

    # se muestra el nombre del alumno usando el metodo obtener_nombre()}
print("✏️Nombre del alumno: ", alumno1.obtener_nombre())
print("✅Promedio del alumno: ", alumno1.obtener_promedio())
    # Se solicita un nuevo promedio al usuario para modificar el dato existente
    # 
nuevo_promedio = float(input("✏️Ingrese un nuevo promedio para el alumno: "))

    # Se llama al método cambiar_promedio para actrualizar el promedio del alumno
alumno1.cambiar_promedio(nuevo_promedio)

    # Se muestra el nhuevo promedio actualizado
print("Nuevo promedio actualizado: ", alumno1.obtener_promedio())