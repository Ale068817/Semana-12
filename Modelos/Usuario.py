# models/usuario.py

from Modelos.Libro import Libro


class Usuario:
    """
    Representa a un usuario registrado en la biblioteca.
    """
    # Conjunto para almacenar IDs de usuario únicos a nivel de clase
    ids_registrados = set()

    def __init__(self, nombre: str, id_usuario: int):
        if id_usuario in Usuario.ids_registrados:
            raise ValueError(f"El ID de usuario {id_usuario} ya está registrado.")

        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista para almacenar los objetos Libro prestados

        # Registrar el ID al crear el usuario
        Usuario.ids_registrados.add(id_usuario)

    def prestar_libro(self, libro: Libro):
        """Añade un libro a la lista de préstamos del usuario."""
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro: Libro):
        """Remueve un libro de la lista de préstamos del usuario."""
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)
        else:
            print(f"El usuario {self.nombre} no tiene el libro '{libro.titulo}' prestado.")

    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.id_usuario})"

    def __repr__(self):
        return f"Usuario(nombre='{self.nombre}', id_usuario={self.id_usuario})"