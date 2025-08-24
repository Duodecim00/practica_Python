import sqlite3

miConexion=sqlite3.connect("GestionProductos")

miCursor=miConexion.cursor()

miCursor.execute('''
    CREATE TABLE IF NOT EXISTS PRODUCTOS (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NOMBRE_ARTICULO VARCHAR(50) UNIQUE, 
    PRECIO INTEGER, 
    SECCION VARCHAR(20))
''')

productos = [
    ( "pelota", 20, "jugueteria"),
    ("pantalon", 15, "confeccion"),
   ( "destornillador", 25, "ferreteria"),
    ( "jarron", 45, "ceramica"),
    ("pantalons", 15, "confeccion")
]

miCursor.executemany("INSERT INTO PRODUCTOS VALUES (NULL,?,?,?)", productos)

#miCursor.execute("INSERT INTO PRODUCTOS VALUES ('AR03','tren',15,'jugueteria')")


miConexion.commit()

miConexion.close()