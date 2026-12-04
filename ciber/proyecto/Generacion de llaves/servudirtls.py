import socket
import ssl

HOST = '192.168.12.3'
PORT = 4000

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile='certificado.pem', keyfile='llave.key')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as servidor:
    servidor.bind((HOST, PORT))
    servidor.listen()
    print("Esperando conexión segura de cliente TLS...")

    conexion, direccion = servidor.accept()
    print("Cliente conectado desde:", direccion)

    # Envolver la conexión con TLS
    with context.wrap_socket(conexion, server_side=True) as conn_tls:
        print("Conexión segura establecida. Versión TLS:", conn_tls.version())

        # Leer mensaje del cliente
        with conn_tls.makefile('rb') as entrada:
            mensaje = entrada.readline().decode('utf-8').removesuffix('\n')

        print("Mensaje del cliente:", mensaje)

        # Responder al cliente
        conn_tls.sendall(b"Servidor TLS responde: OK\n")
