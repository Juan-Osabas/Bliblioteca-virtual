import sqlite3

def conectar():
    return sqlite3.connect("Books.db")

def crear_tabla():
    with conectar() as conexion:
        cursor = conexion.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT,
            autor TEXT,
            fecha INTEGER,
            genero TEXT
        
        )            
                       
        """)
        
    