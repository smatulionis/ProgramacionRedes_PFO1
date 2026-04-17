import socket

# Configuración del servidor
HOST = "localhost"
PORT = 5000

# Función con lógica del cliente
def iniciar_cliente():
    while True:

        mensaje = input("Escriba un mensaje (o 'éxito' para salir): ")

        if mensaje == "éxito":
            print("Finalizando cliente...")
            break

        try:

            # Creamos socket, conectamos al servidor, enviamos mensaje y recibimos respuesta del servidor
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            client_socket.connect((HOST, PORT))

            client_socket.sendall(mensaje.encode("utf-8"))

            respuesta = client_socket.recv(1024).decode("utf-8")

            print("Respuesta del servidor:", respuesta)

            client_socket.close()

        except ConnectionRefusedError:
            print("No se pudo conectar al servidor.")
        except Exception as e:
            print("Error:", e)

iniciar_cliente()