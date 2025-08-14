'''
Crear una clase Libro con los siguientes atributos:

Título
Autor
Año de publicación
Estado (disponible o prestado)
'''

class Libro:
    # Incluir un método constructor para inicializar los atributos del libro.
    def __init__(self, titulo, autor, anio, estado="disponible"):
        self.__titulo = titulo
        self.__autor = autor
        self.__anio = anio
        self.__estado = estado


    # Métodos de la clase Libro:

    #Incluir un método __str__ para representar un libro en formato legible (por ejemplo: 
    # "Título: El Quijote, Autor: Cervantes, Año: 1605, Estado: Disponible").
    def __str__(self):
        return f"Titulo: {self.__titulo}, Autor: {self.__autor}, Año: {self.__anio}, Estado: {self.__estado}"
    

    #Crear métodos accesores (getters) y mutadores (setters) para los atributos.
    #setters
    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor
    
    def get_anio(self):
        return self.__anio
    
    def get_estado(self):
        return self.__estado

    #setter de estado
    def set_estado(self, nuevo_estado):
        self.__estado = nuevo_estado
        print(f"Se cambio el estado del libro {self.__titulo} a: {nuevo_estado} 📍")

