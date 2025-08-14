'''
Crear una clase Biblioteca que contenga los siguientes métodos:

Agregar un libro
Eliminar un libro por su título
Listar todos los libros disponibles
Buscar un libro por su título
Marcar un libro como prestado
Devolver un libro prestado
'''
from libro import Libro

class Biblioteca:
    def __init__(self, archivo):
        self.archivo = archivo
        self.libros = []


    #archivo inicial
    def crear_archivo(self):
        try:
            with open(self.archivo, "w", encoding="utf-8") as biblioteca:
                biblioteca.write("El Quijote, Cervantes, 1605, disponible\n")
        except FileNotFoundError:
            print("No se encontró el archivo ❌")
        except IOError:
            print("No se pudo leer/modificar el archivo")


    #Listar todos los libros disponibles
    def mostrar_libros(self):
        try:
            with open(self.archivo, "r", encoding="utf8") as biblioteca:
                contenido = biblioteca.readlines()
                print("\nMostrando todos los libros 📕\n")
                if not contenido:
                    print("La biblioteca está vacia 💔😣")
                    return
                
                for cont in contenido:
                    print(cont)
        except FileNotFoundError:
            print("No se encontró el archivo ❌")


    # Agregar libro
    def agregar_libro(self):
        print("\nAgregar libro a la biblioteca 📚\n")

        try:
            titulo = input("Ingresa el título del libro: ").strip().capitalize()
            autor = input("Ingresa el nombre del autor: ").strip().capitalize()
            anio = int(input("Ingresa el año: "))

            with open(self.archivo, "a", encoding="utf8") as biblioteca:
                biblioteca.write(f"{titulo}, {autor}, {anio}, disponible\n")

            nuevo_libro = Libro(titulo, autor, anio)
            self.libros.append(nuevo_libro)
            print(f"\nLibro {titulo} agregado ✅\n")

        except ValueError:
            print("Valor invalido para año ❌")
        except Exception as e:
            print(f"Ocurrio un error: {e}")


    #lerr biblioteca
    def leer_biblioteca(self):
        self.libros = []
        try:
            with open(self.archivo, "r", encoding="utf8") as biblioteca:

                    for libro in biblioteca:
                        datos = libro.strip().split(",")
                        if len(datos) == 4:
                            titulo, autor, anio, estado = datos

                            self.libros.append(Libro(titulo, autor, int(anio), estado))
        except FileNotFoundError:
            print("No se encontro el archivo ❌")
    

    #buscar libro
    def buscar_libro(self):
        print("\nBuscador de libros 🔎\n")
        try:
            self.leer_biblioteca()

            libro_buscado = input("Que libro buscas?: ").strip().lower()

            for libro in self.libros:
                if libro_buscado in libro.get_titulo().lower():
                    print("\nLibro encontrado! ✨\n")
                    print(libro)
                    return libro
                        
            print(f"No se encontro el libro {libro_buscado} 😣")
            return None
        except Exception as e:
            print(f"Error {e}")
        return None
    

    # Marcar un libro como prestado
    def prestar_libro(self):
        print("\nRegistrar prestamo de libro 📙")
        try:
            self.leer_biblioteca()

            libro_encontrado = self.buscar_libro()

            if libro_encontrado:
                libro_encontrado.set_estado("prestado") 

                with open(self.archivo, "w", encoding="utf8") as biblioteca:
                    for libro in self.libros:
                        biblioteca.write(f"{libro.get_titulo()},{libro.get_autor()}, {libro.get_anio()}, {libro.get_estado()}\n")
                print("Libro prestado, se actualizo el estado ✅")
            else:
                print("No se encontró el libro ❌")
        except FileNotFoundError:
            print("No se encontró el archivo ❌")
        except Exception as e:
            print(f"Error {e}")


    #Devolver un libro prestado
    def devolver_libro(self):
        print("\nRegistrar la devolución de un libro 📗")
        try:
            self.leer_biblioteca()

            libro_encontrado = self.buscar_libro()

            if libro_encontrado:
                libro_encontrado.set_estado("disponible") 

                with open(self.archivo, "w", encoding="utf8") as biblioteca:
                    for libro in self.libros:
                        biblioteca.write(f"{libro.get_titulo()},{libro.get_autor()}, {libro.get_anio()}, {libro.get_estado()}\n")
                print("Libro devuelto, se actualizo el estado ✅")
            else:
                print("No se encontró el libro ❌")
        except FileNotFoundError:
            print("No se encontró el archivo ❌")
        except Exception as e:
            print(f"Error {e}")    


    #Eliminar un libro por su título
    def eliminar_libro(self):
        print("\nEliminar libro ⛔")
        try:
            self.leer_biblioteca()

            libro_encontrado = self.buscar_libro()

            if libro_encontrado:
                confirmar = input("Estás seguro de eliminar este libro? (si/no): ").strip().lower()

                if confirmar == "si":
                    self.libros.remove(libro_encontrado)

                    with open(self.archivo, "w", encoding="utf8") as biblioteca:
                        for libro in self.libros:
                            biblioteca.write(f"{libro.get_titulo()},{libro.get_autor()}, {libro.get_anio()}, {libro.get_estado()}\n")
                    print("Libro eliminado ⛔")
                else:
                    print("Eliminación cancelada ✖")
            else:
                print("No se encontró el libro ❌")
        except FileNotFoundError:
            print("No se encontró el archivo ❌")
        except Exception as e:
            print(f"Error {e}")  