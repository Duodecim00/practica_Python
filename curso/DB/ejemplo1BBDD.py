import sqlite3

miConexion=sqlite3.connect("miprimerDB")

miCursor=miConexion.cursor()

#miCursor.execute("CREATE TABLE IF NOT EXISTS PRODUCTOS (NOMBRE_ARTICULO VARCHAR(50), PRECIO INTEGER, SECCION VARCHAR(20))")

#miCursor.execute("INSERT INTO PRODUCTOS VALUES ('BALOR',200,'DEPORTES')")

#variosProductos = [
#    ("Camisera", 10, "Deportes"),
#    ("Jarron", 90, "Ceramica"),
#    ("Camion", 20, "Jugueteria"),
#]

#miCursor.executemany("INSERT INTO PRODUCTOS VALUES (?,?,?)", variosProductos)

miCursor.execute("SELECT * FROM PRODUCTOS")

variosProductos=miCursor.fetchall()

#---me muestra la informacion como una lista---
#print(variosProductos)

#mostrar de forma separada
for producto in variosProductos:
    print("nombre articulo: ",producto[0], " precio:", producto[1], " seccion: ",producto[2])


miConexion.commit()

miConexion.close()