import mysql.connector
from mysql.connector import Error

def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="bd_ventas_ropa"
        )
        return conexion
    except Error as e:
        print(f"Error de conexión a MySQL: {e}")
        return None
