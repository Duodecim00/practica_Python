import sqlite3

miConexion=sqlite3.connect("GestionProductos")

miCursor=miConexion.cursor()


#-----DELETE-----
# Eliminar un producto por nombre
miCursor.execute("DELETE FROM PRODUCTOS WHERE ID=5")

#-----UPDATE-----
# Actualizar el precio de un producto
# miCursor.execute("UPDATE PRODUCTOS SET PRECIO=35 WHERE NOMBRE_ARTICULO='pelota'")

#---SELECT con WHERE---
#miCursor.execute("SELECT * FROM PRODUCTOS WHERE SECCION='confeccion'")
#productos=miCursor.fetchall()
#print(productos)


miConexion.commit()

miConexion.close()