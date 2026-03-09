

class Libro:
    """
    Representa un libro dentro del sistema.
    """

    def __init__(self, titulo: str, autor: str, isbn: str, categoria: str):
        self._datos = (titulo, autor)  # Tupla inmutable para título y autor
        self.isbn = isbn
        self.categoria = categoria

    @property
    def titulo(self):
        return self._datos[0]

    @property
    def autor(self):
        return self._datos[1]

    def __str__(self):
        return f"'{self.titulo}' por {self.autor} (ISBN: {self.isbn}, Categoría: {self.categoria})"

    def __repr__(self):
        return f"Libro(titulo='{self.titulo}', autor='{self.autor}', isbn='{self.isbn}')"