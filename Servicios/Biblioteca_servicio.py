# services/biblioteca_servicio.py

from Modelos.Libro import Libro
from Modelos.Usuario import Usuario


class BibliotecaServicio:
    """
    Gestiona la lógica del sistema de la biblioteca.
    Administra libros, usuarios, préstamos y devoluciones.
    """

    def __init__(self):
        # Diccionario para almacenar libros disponibles, clave: ISBN
        self.catalogo_libros = {}
        # Diccionario para almacenar usuarios registrados, clave: ID de usuario
        self.usuarios_registrados = {}

        # --- Funcionalidades de Libros ---

    def añadir_libro(self, libro: Libro):
        if libro.isbn in self.catalogo_libros:
            print(f"El libro con ISBN {libro.isbn} ya existe en el catálogo.")
            return
        self.catalogo_libros[libro.isbn] = libro
        print(f"Libro '{libro.titulo}' añadido correctamente.")

    def quitar_libro(self, isbn: str):
        if isbn in self.catalogo_libros:
            libro_eliminado = self.catalogo_libros.pop(isbn)
            print(f"Libro '{libro_eliminado.titulo}' eliminado del catálogo.")
        else:
            print(f"No se encontró un libro con ISBN {isbn}.")

    # --- Funcionalidades de Usuarios ---
    def registrar_usuario(self, usuario: Usuario):
        if usuario.id_usuario in self.usuarios_registrados:
            print(f"El usuario con ID {usuario.id_usuario} ya está registrado.")
            return
        self.usuarios_registrados[usuario.id_usuario] = usuario
        print(f"Usuario '{usuario.nombre}' registrado correctamente.")

    def dar_de_baja_usuario(self, id_usuario: int):
        if id_usuario in self.usuarios_registrados:
            usuario_eliminado = self.usuarios_registrados.pop(id_usuario)
            # También removemos el ID del conjunto de la clase Usuario
            Usuario.ids_registrados.discard(id_usuario)
            print(f"Usuario '{usuario_eliminado.nombre}' dado de baja.")
        else:
            print(f"No se encontró un usuario con ID {id_usuario}.")

    # --- Funcionalidades de Préstamo y Devolución ---
    def prestar_libro(self, isbn: str, id_usuario: int):
        if isbn not in self.catalogo_libros:
            print("Error: Libro no encontrado en el catálogo.")
            return
        if id_usuario not in self.usuarios_registrados:
            print("Error: Usuario no registrado.")
            return

        libro = self.catalogo_libros[isbn]
        usuario = self.usuarios_registrados[id_usuario]

        usuario.prestar_libro(libro)
        # Opcional: Podríamos mover el libro a una colección de "no disponibles"
        print(f"Libro '{libro.titulo}' prestado a {usuario.nombre}.")

    def devolver_libro(self, isbn: str, id_usuario: int):
        if id_usuario not in self.usuarios_registrados:
            print("Error: Usuario no registrado.")
            return

        usuario = self.usuarios_registrados[id_usuario]
        # Buscamos el libro en la lista de prestados del usuario
        libro_a_devolver = next((libro for libro in usuario.libros_prestados if libro.isbn == isbn), None)

        if libro_a_devolver:
            usuario.devolver_libro(libro_a_devolver)
            print(f"Libro '{libro_a_devolver.titulo}' devuelto por {usuario.nombre}.")
        else:
            print(f"El usuario {usuario.nombre} no tiene el libro con ISBN {isbn} prestado.")

    # --- Funcionalidades de Búsqueda ---
    def buscar_libros(self, titulo=None, autor=None, categoria=None):
        resultados = []
        for libro in self.catalogo_libros.values():
            coincide_titulo = titulo is None or titulo.lower() in libro.titulo.lower()
            coincide_autor = autor is None or autor.lower() in libro.autor.lower()
            coincide_categoria = categoria is None or categoria.lower() in libro.categoria.lower()

            if coincide_titulo and coincide_autor and coincide_categoria:
                resultados.append(libro)
        return resultados

    def listar_libros_prestados_a_usuario(self, id_usuario: int):
        if id_usuario not in self.usuarios_registrados:
            print("Error: Usuario no registrado.")
            return []

        usuario = self.usuarios_registrados[id_usuario]
        return usuario.libros_prestados