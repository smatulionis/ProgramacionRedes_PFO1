import socket
import sqlite3
from datetime import datetime

# Configuración del servidor y BD
HOST = "localhost" 
PORT = 5000        
DB_NAME = "chat.db" 

# Creación de la BD y sus tablas
def inicializar_db():

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS mensajes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contenido TEXT NOT NULL,
            fecha_envio TEXT NOT NULL,
            ip_cliente TEXT NOT NULL
        )
        """)

        conn.commit()
        conn.close()

    except sqlite3.Error as e:
        print(f"Error al acceder a la base de datos: {e}")

# Función para guardar mensajes recibidos en la BD
def guardar_mensaje(contenido, fecha_envio, ip_cliente):

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
        VALUES (?, ?, ?)
        """, (contenido, fecha_envio, ip_cliente))

        conn.commit()
        conn.close()

    except sqlite3.Error as e:
        print(f"Error al guardar mensaje en la DB: {e}")

#Configuración del socket TCP/IP
def inicializar_socket():

    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        print(f"Servidor escuchando en {HOST}:{PORT}")

        return server_socket

    except OSError as e:
        print(f"Error al iniciar el servidor (puerto ocupado): {e}")
        return None

# Función para recibir conexiones de clientes
def aceptar_conexiones(server_socket):

    while True:
        try:
            client_socket, addr = server_socket.accept()
            ip_cliente = addr[0]

            mensaje = client_socket.recv(1024).decode("utf-8")

            if mensaje:
                fecha_envio = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                guardar_mensaje(mensaje, fecha_envio, ip_cliente)

                respuesta = f"Mensaje recibido: {fecha_envio}"
                client_socket.sendall(respuesta.encode("utf-8"))

            client_socket.close()

        except Exception as e:
            print(f"Error manejando cliente: {e}")


# Inicializamos DB, socket y servidor entra en modo escucha
inicializar_db()

server_socket = inicializar_socket()

if server_socket:
    aceptar_conexiones(server_socket)

