from base_datos_libros import conectar

def agregar_libro(titulo,autor,fecha,genero):
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO books (titulo,autor,fecha,genero) VALUES (? ,?,?,?) ",
            (titulo,autor,fecha,genero)
        )
        print("Libro agregado correctamente")
        
def ver_libros():
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute('SELECT * FROM books')
        datos = cursor.fetchall()
        if not datos:
            print("No se han agregado libros a la biblioteca")
            return
        for libros in datos:
            print(f"Id: {libros[0]} | Titulo: {libros[1]} | Autor: {libros[2]} | Fecha: {libros[3]} | Genero: {libros[4]}")
            
def buscar_libros(autor):
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM books WHERE autor LIKE ?", (f"%{autor}%",))
        resultado = cursor.fetchall()
        if resultado:
         for libros in resultado:
             print(f"Id: {libros[0]} | Titulo: {libros[1]} | Autor: {libros[2]} | Fecha: {libros[3]} | Genero: {libros[4]}")
        else:
         print("No se encontro ningun libro")
        
def eliminar_libro(id):
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute(
            "DELETE FROM books WHERE id = ?",
            (id,)
        )
        if cursor.rowcount == 0:
            print("No se encontro el libro")
        else:
            print("Libro eliminado correctamente")

def actualizar_libro(id,titulo,autor,fecha,genero):
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ? ", (id,))
        libro = cursor.fetchone()
        if not libro:
            print("No se encontro el libro")
            return
        cursor.execute("UPDATE books SET titulo = ?, autor = ?, fecha = ?, genero = ? WHERE id = ?", (titulo,autor,fecha,genero,id))
        print("Libro actualizado correctamente")
        

def actualizar_libro(id, titulo, autor, fecha, genero):
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ?", (id,))
        libro = cursor.fetchone()
        if not libro:
            print("No se encontró el libro")
            return

        # Si el usuario deja el campo vacío, se conserva el valor anterior
        titulo_final = titulo if titulo.strip() != "" else libro[1]
        autor_final = autor if autor.strip() != "" else libro[2]
        fecha_final = fecha if fecha.strip() != "" else libro[3]
        genero_final = genero if genero.strip() != "" else libro[4]

        cursor.execute(
            "UPDATE books SET titulo = ?, autor = ?, fecha = ?, genero = ? WHERE id = ?",
            (titulo_final, autor_final, fecha_final, genero_final, id)
             )
        if cursor.rowcount == 0:
            print("No se realizaron cambios")
        else:
            print("Libro actualizado correctamente")