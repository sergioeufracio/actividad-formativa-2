# Clase base Estudiante
class Estudiante:
    # Constructor de la clase base
    def __init__(self, nombre, edad, carrera, ciudad):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.ciudad = ciudad

    # Método para mostrar información general del estudiante
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Carrera: {self.carrera}")
        print(f"Ciudad: {self.ciudad}")
        print("-----------------------------")

    # Método para actualizar la carrera del estudiante
    def actualizar_carrera(self, nueva_carrera):
        self.carrera = nueva_carrera
        print(f"{self.nombre} ahora estudia {self.carrera}")


# Clase derivada EstudiantePresencial
# Hereda los atributos y métodos de la clase Estudiante
class EstudiantePresencial(Estudiante):

    # Constructor de la clase derivada
    def __init__(self, nombre, edad, carrera, ciudad, horario):
        # super() permite reutilizar el constructor de la clase base
        super().__init__(nombre, edad, carrera, ciudad)
        # Atributo exclusivo de EstudiantePresencial
        self.horario = horario

    # Sobrescritura del método mostrar_info()
    def mostrar_info(self):
        # Se llama al método de la clase base para reutilizar su funcionalidad
        super().mostrar_info()
        print(f"Tipo de estudiante: Presencial")
        print(f"Horario de clases: {self.horario}")
        print("-----------------------------")

    # Método exclusivo de la clase EstudiantePresencial
    def asistir_clase(self):
        print(f"{self.nombre} asiste a clases presenciales en el horario de {self.horario}.")


# Clase derivada EstudianteEnLinea
# Hereda los atributos y métodos de la clase Estudiante
class EstudianteEnLinea(Estudiante):

    # Constructor de la clase derivada
    def __init__(self, nombre, edad, carrera, ciudad, plataforma):
        # Reutilización del constructor de la clase base
        super().__init__(nombre, edad, carrera, ciudad)
        # Atributo exclusivo de EstudianteEnLinea
        self.plataforma = plataforma

    # Sobrescritura del método mostrar_info()
    def mostrar_info(self):
        # Se reutiliza el método mostrar_info() de la clase base
        super().mostrar_info()
        print(f"Tipo de estudiante: En línea")
        print(f"Plataforma de estudio: {self.plataforma}")
        print("-----------------------------")

    # Método exclusivo de la clase EstudianteEnLinea
    def tomar_clase_virtual(self):
        print(f"{self.nombre} toma sus clases en línea mediante {self.plataforma}.")


# Programa principal
def main():

    # Instanciación de un objeto de la clase derivada EstudiantePresencial
    estudiante_presencial = EstudiantePresencial(
        "Sergio Eufracio",
        29,
        "Ingeniería en Desarrollo de Software",
        "Monterrey",
        "Turno vespertino"
    )

    # Mostrar información del estudiante presencial
    estudiante_presencial.mostrar_info()

    # Ejecutar método exclusivo de la clase derivada
    estudiante_presencial.asistir_clase()

    # Actualizar carrera usando un método heredado de la clase base
    estudiante_presencial.actualizar_carrera("Electromecánica")

    # Mostrar nuevamente la información
    estudiante_presencial.mostrar_info()


    # Instanciación de un objeto de la clase derivada EstudianteEnLinea
    estudiante_linea = EstudianteEnLinea(
        "Ana López",
        25,
        "Ingeniería en Software",
        "Guadalupe",
        "Google Classroom"
    )

    # Mostrar información del estudiante en línea
    estudiante_linea.mostrar_info()

    # Ejecutar método exclusivo de la clase derivada
    estudiante_linea.tomar_clase_virtual()

    # Actualizar carrera usando el método heredado de la clase base
    estudiante_linea.actualizar_carrera("Programación")

    # Mostrar nuevamente la información
    estudiante_linea.mostrar_info()


# Ejecutar el programa principal
if __name__ == "__main__":
    main()