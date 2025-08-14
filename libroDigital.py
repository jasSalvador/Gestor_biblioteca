from libro import Libro

# Crea una clase LibroDigital que herede de la clase Libro y agregue un atributo adicional formato (ej. PDF, ePub).
class LibroDigital(Libro):

    def __init__(self, titulo, autor, anio, formato, estado="disponible"):
        super().__init__(titulo, autor, anio, estado)
        self.formato = formato


    # Sobreescribe el método __str__ para mostrar también el formato del libro digital.
    def __str__(self):
        return f"{super().__str__()}, Formato: {self.formato}"