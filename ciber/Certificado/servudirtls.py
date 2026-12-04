import socket
import ssl

HOST = '192.168.12.3'
PORT = 4000

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

context.load_cert_chain(
    certfile='certificado.pem',
    keyfile='private.pem'
)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:

    servidor.bind((HOST, PORT))
    servidor.listen(1)

    print("Esperando conexión TLS...")

    conexion, direccion = servidor.accept()

    with context.wrap_socket(
        conexion,
        server_side=True
    ) as conn_tls:

        print("Cliente conectado:", direccion)
        print("Versión TLS:", conn_tls.version())

        mensaje = conn_tls.recv(1024).decode('utf-8')

        print("Mensaje recibido:")
        print(mensaje)

        respuesta = "Servidor TLS responde: OK\n"

        conn_tls.sendall(
            respuesta.encode('utf-8')
        )

print("Servidor finalizado")