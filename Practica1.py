from abc import ABC, abstractmethod
import random
import string

class MaterialBiblioteca(ABC):
    def __init__(self, titulo, autor):
        self.__titulo = titulo
        self.__autor = autor
        self.__codigo = self.__generadordecodigo()
        self.__prestado = False

    def __generadordecodigo(self):
        letras = ''.join(random.choice(string.ascii_uppercase)for _ in range(5))
        numeros = ''.join(random.choice(string.digits)for _ in range(3))
        return letras + numeros

    def get_titulo(self):
        return self.__titulo

    def set_titulo(self, nuevo_titulo):
        self.__titulo = nuevo_titulo

    def get_autor(self):
        return self.__autor

    def set_autor(self, nuevo_autor):
        self.__autor = nuevo_autor

    def get_codigo(self):
        return self.__codigo

    def get_estado(self):
        return "Prestado" if self.__prestado else "Disponible"

    def prestar(self):
        if not self.__prestado:
            self.__prestado = True
            print(f"Material '{self.__titulo}' prestado con éxito.")
        else:
            print(f"El material '{self.__titulo}' ya fue prestado.")

    def devolver(self):
        if self.__prestado:
            self.__prestado = False
            print(f"Material '{self.__titulo}' devuelto con éxito.")
        else:
            print(f"El material '{self.__titulo}' no ha sido prestado.")

    @abstractmethod
    def mostrar_informacion(self):
        pass

class LibroF(MaterialBiblioteca):
    def __init__(self, titulo, autor, numero_ejemplar):
        super().__init__(titulo, autor)
        self.__numero_ejemplar = numero_ejemplar
        self.__dias_prestamo = 7

    def get_numero_ejemplar(self):
        return self.__numero_ejemplar

    def mostrar_informacion(self):
        print("LIBRO FÍSICO")
        print(f"Título: {self.get_titulo()}")
        print(f"Autor: {self.get_autor()}")
        print(f"Código: {self.get_codigo()}")
        print(f"Número Ejemplar: {self.__numero_ejemplar}")
        print(f"Días máximo de préstamo: {self.__dias_prestamo}")
        print(f"Estado: {self.get_estado()}")

class LibroD(MaterialBiblioteca):
    def __init__(self, titulo, autor, tamaño_mb):
        super().__init__(titulo, autor)
        self.__tamaño_mb = tamaño_mb
        self.__dias_prestamo = 3

    def get_tamaño_mb(self):
        return self.__tamaño_mb

    def mostrar_informacion(self):
        print("LIBRO DIGITAL")
        print(f"Título: {self.get_titulo()}")
        print(f"Autor: {self.get_autor()}")
        print(f"Código: {self.get_codigo()}")
        print(f"Tamaño: {self.__tamano_mb} MB")
        print(f"Días máximo de préstamo: {self.__dias_prestamo}")
        print(f"Estado: {self.get_estado()}")

class NodoMaterial:
    def __init__(self, material):
        self.material = material
        self.siguiente = None

class Biblioteca:
    def __init__(self):
        self.cabeza = None

    def agregar_material(self, material):
        nuevo = NodoMaterial(material)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def buscar_codigo(self, codigo):
        actual = self.cabeza
        while actual:
            if actual.material.get_codigo() == codigo:
                return actual.material
            actual = actual.siguiente
        return None

    def mostrar_todos(self):
        actual = self.cabeza
        if not actual:
            print("La biblioteca está vacía.")
            return
        while actual:
            actual.material.mostrar_informacion()
            print("-" * 30)
            actual = actual.siguiente

def menu():
    biblioteca = Biblioteca()

    while True:
        print("\n SISTEMA DE BIBLIOTECA")
        print("1. Registrar libro físico")
        print("2. Registrar libro digital")
        print("3. Prestar material")
        print("4. Devolver material")
        print("5. Ver todos los materiales")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            numero = input("Número de ejemplar: ")
            libro = LibroF(titulo, autor, numero)
            biblioteca.agregar_material(libro)
            print("Libro físico registrado.")

        elif opcion == "2":
            titulo = input("Título: ")
            autor = input("Autor: ")
            tamano = input("Tamaño del archivo (MB): ")
            libro = LibroD(titulo, autor, tamano)
            biblioteca.agregar_material(libro)
            print("Libro digital registrado.")

        elif opcion == "3":
            codigo = input("Código del material a prestar: ")
            material = biblioteca.buscar_codigo(codigo)
            if material:
                material.prestar()
            else:
                print("No se encontró el libro.")

        elif opcion == "4":
            codigo = input("Código del material a devolver: ")
            material = biblioteca.buscar_codigo(codigo)
            if material:
                material.devolver()
            else:
                print("No se encontró el material.")

        elif opcion == "5":
            biblioteca.mostrar_todos()

        elif opcion == "6":
            print("Saliendo...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()
