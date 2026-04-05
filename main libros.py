from base_datos_libros import crear_tabla
from funciones_libros import *

crear_tabla()

def menu():
    while True:
        try:
            print("---Menu---")
            print("1. Agregar libro")
            print("2. Ver libros")
            print("3. Buscar libro por autor")
            print("4. Eliminar libro")
            print("5. Actualizar libro")
            print("6. Salir")
            
            opcion = input("Ingrese una opcion:")
            if opcion == "1":
                titulo = input("Titulo:")
                autor = input("Autor:")
                fecha = input('Fecha:')
                genero = input("Genero:")
                agregar_libro(titulo,autor,fecha,genero)
                
            elif opcion== "2":
                 ver_libros()
                 
            elif opcion == "3":
                autor=input("Ingrese el autor:")
                buscar_libros(autor)
                
            elif opcion == "4":
                id = int(input("Ingrese el id el libro a eliminar:"))
                eliminar_libro(id)
                
            elif opcion == "5":
                id = int(input("Id del libro a actualizar:"))
                print("Ingrese los nuevos datos del libro:")
                print("Deje en blanco si no desea cambiar un campo.")
                titulo= input("Titulo nuevo:")
                autor= input("Autor nuevo:")
                fecha= input("Fecha nueva:")
                genero= input("Genero nuevo:")
                actualizar_libro(id,titulo,autor,fecha,genero)
            
            elif opcion == "6": 
                print("Saliendo del programa...")
                break
            else:
                print("Opcion no valida. Intente de nuevo.")
        except ValueError:
            print("Entrada no valida. Por favor ingrese un numero.")
            
menu()
                