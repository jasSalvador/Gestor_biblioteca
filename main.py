'''
Objetivo

Desarrollar un sistema de gestión de biblioteca utilizando el paradigma de POO. 
Crear clases para representar libros y una biblioteca, manejando atributos, métodos y la colaboración entre objetos. 
Además, el sistema deberá permitir almacenar información sobre los libros en un archivo para persistencia de datos.
'''

from libro import Libro
from biblioteca import Biblioteca
from libroDigital import LibroDigital

#crear archivo txt
biblio = Biblioteca("biblioteca.txt")

#libros digitales
libro_digital = LibroDigital("Orgullo y prejuicio", "Jane Austen", 1813, "ePUB")
libro_digital2 = LibroDigital("Ana Frank", "Ana Frank", 1947, "PDF")

biblio.leer_biblioteca()

def menu():
    try:
        while True:
            print("\nGestor de Biblioteca 📚\n")
            print("1. Agregar libro")
            print("2. Eliminar libro")
            print("3. Ver todos los libros")
            print("4. Buscar libro 🔎")
            print("5. Registrar libro prestado")
            print("6. Registrar libro devuelto")
            print("7. Ver libros digitales")
            print("8. Resetear biblioteca")
            print("9. Salir")

            opcion = input("\nIngresa una opción: ")
            
            if opcion == "1":
                biblio.agregar_libro()

            elif opcion == "2":
                biblio.eliminar_libro()

            elif opcion == "3":
                biblio.mostrar_libros()

            elif opcion == "4":
                biblio.buscar_libro()

            elif opcion == "5":
                biblio.prestar_libro()

            elif opcion == "6":
                biblio.devolver_libro()

            elif opcion == "7":
                print("\nLibros digitales 📱")
                print(libro_digital)
                print(libro_digital2)

            elif opcion == "8":
                reescribir_archivo()

            elif opcion == "9":
                break

            else:
                raise ValueError("Opción inválida ❌")
    except Exception as e:
        print(f"Se produjo un error {e}")


def reescribir_archivo():
    print("\n🚨 Estás por eliminar toda la biblioteca! 🚨")
    try:
        aceptar = input("Estas seguro de reescribir el archivo y volver a crear la biblioteca? (si/no): ").strip().lower()
        if aceptar == "si":
            biblio.crear_archivo()
            print("Se reseteo la biblioteca 💥")
        else:
            ("Reseteo cancelado")
    except Exception as e:
        print("Ocurrio un error: {e}")


menu()