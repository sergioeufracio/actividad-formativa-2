# Clase Estudiante
class Estudiante:
    # Constructor con atributos personalizados
    def __init__(self, nombre, edad, carrera, ciudad):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.ciudad = ciudad

    # Método para mostrar información
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Carrera: {self.carrera}")
        print(f"Ciudad: {self.ciudad}")
        print("-----------------------------")

    # Método para actualizar carrera
    def actualizar_carrera(self, nueva_carrera):
        self.carrera = nueva_carrera
        print(f"{self.nombre} ahora estudia {self.carrera}")


# Programa principal
def main():
    # Instanciación de objeto con tus datos reales
    estudiante1 = Estudiante("Sergio Eufracio", 29, "Ingeniería en Desarrollo de Software", "Monterrey")

    # Mostrar información inicial
    estudiante1.mostrar_info()

    # Actualizar carrera y mostrar nuevamente
    estudiante1.actualizar_carrera("Electromecánica")
    estudiante1.mostrar_info()


if __name__ == "__main__":
    main()
