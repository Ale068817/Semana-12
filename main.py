# main.py

from Modelos.Libro import Libro
from Modelos.Usuario import Usuario
from Servicios.Biblioteca_servicio import BibliotecaServicio


def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL ---")
    print("1. Añadir libro")
    print("2. Quitar libro")
    print("3. Registrar usuario")
    print("4. Dar de baja usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Buscar libros")
    print("8. Listar libros prestados a un usuario")
    print("9. Salir")
    return input("Seleccione una opción: ")


def main():
    biblioteca = BibliotecaServicio()

    while True:
        opcion = mostrar_menu()

        if opcion == '1':  # Añadir libro
            try:
                titulo = input("Título: ")
                autor = input("Autor: ")
                isbn = input("ISBN: ")
                categoria = input("Categoría: ")
                nuevo_libro = Libro(titulo, autor, isbn, categoria)
                biblioteca.añadir_libro(nuevo_libro)
            except Exception as e:
                print(f"Error al añadir el libro: {e}")

        elif opcion == '2':  # Quitar libro
            isbn = input("ISBN del libro a eliminar: ")
            biblioteca.quitar_libro(isbn)

        elif opcion == '3':  # Registrar usuario
            try:
                nombre = input("Nombre del usuario: ")
                id_usuario = int(input("ID de usuario (número): "))
                nuevo_usuario = Usuario(nombre, id_usuario)
                biblioteca.registrar_usuario(nuevo_usuario)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"Error al registrar el usuario: {e}")

        elif opcion == '4':  # Dar de baja usuario
            try:
                id_usuario = int(input("ID del usuario a dar de baja: "))
                biblioteca.dar_de_baja_usuario(id_usuario)
            except ValueError:
                print("El ID debe ser un número.")

        elif opcion == '5':  # Prestar libro
            try:
                isbn = input("ISBN del libro a prestar: ")
                id_usuario = int(input("ID del usuario que recibe el préstamo: "))
                biblioteca.prestar_libro(isbn, id_usuario)
            except ValueError:
                print("El ID de usuario debe ser un número.")

        elif opcion == '6':  # Devolver libro
            try:
                isbn = input("ISBN del libro a devolver: ")
                id_usuario = int(input("ID del usuario que devuelve el libro: "))
                biblioteca.devolver_libro(isbn, id_usuario)
            except ValueError:
                print("El ID de usuario debe ser un número.")

        elif opcion == '7':  # Buscar libros
            print("Deje en blanco los campos que no quiera usar para la búsqueda.")
            titulo = input("Buscar por título: ") or None
            autor = input("Buscar por autor: ") or None
            categoria = input("Buscar por categoría: ") or None

            resultados = biblioteca.buscar_libros(titulo, autor, categoria)
            if resultados:
                print("\n--- Resultados de la búsqueda ---")
                for libro in resultados:
                    print(libro)
            else:
                print("No se encontraron libros que coincidan con los criterios.")

        elif opcion == '8':  # Listar libros prestados
            try:
                id_usuario = int(input("ID del usuario: "))
                libros_prestados = biblioteca.listar_libros_prestados_a_usuario(id_usuario)
                if libros_prestados:
                    print(f"\nLibros prestados al usuario con ID {id_usuario}:")
                    for libro in libros_prestados:
                        print(f" - {libro}")
                else:
                    print("El usuario no tiene libros prestados o no fue encontrado.")
            except ValueError:
                print("El ID de usuario debe ser un número.")

        elif opcion == '9':  # Salir
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()

