# Gestor de Biblioteca 📚

Este proyecto, desarrollado en Python, implementa un gestor de libros usando Programación orientada a objetos (POO). Permite agregar, buscar, prestar, devolver, eliminar y listar libros, guardando los datos en un archivo de texto (.txt) para persistencia. También permite reescribir la biblioteca completa. El proyecto está modularizado en diferentes archivos.


## Contexto 🎯

Se necesita crear una pequeña aplicación para gestionar los libros de una biblioteca. La biblioteca puede tener varios libros, y se deben poder agregar, eliminar y listar libros. Además, se debe guardar la información de los libros para persistencia de datos.

Para lograr esto, se utilizan conceptos de programación orientada a objetos, como encapsulación, abstracción y polimorfismo, junto con el manejo de archivos para guardar la información en un archivo de texto.


## Funcionalidades ✨

1. **Agregar libro**
2. **Eliminar libro**
3. **Ver todos los libros**
4. **Buscar libro**
5. **Registrar libro prestado**
6. **Registrar libro devuelto**
7. **Ver libros digitales**
8. **Reescribir (resetear) el inventario**
9. **Salir del programa**


## Estructura del proyecto 📌

- `libro.py` -> Contiene la clase `Libro` con getters, setters y método `__str__`.
- `biblioteca.py` -> Contiene la clase `Biblioteca` con todos los métodos para gestionar los libros.
- `libroDigital.py` -> Contiene la clase `LibroDigital` que hereda de `Libro`.
- `main.py` -> Contiene el menú principal para interacción con el usuario, una función para reescribir el archivo y creación de libros digitales.
- `biblioteca.txt` -> Archivo de texto donde se guarda la información los libros.


## Ejecución 🚀
1. Clona o descarga el repositorio
2. Ejecuta el archivo principal (main.py)
3. Sigue las instrucciones del menú en consola para gestionar la biblioteca.



