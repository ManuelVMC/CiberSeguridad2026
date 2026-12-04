import socket
import ssl

HOST = '192.168.12.10'  
PORT = 4000


contexto = ssl.create_default_context()

contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        # Pasa el HOST real o deshabilita la verificación
        with contexto.wrap_socket(conexion, server_hostname=HOST) as cliente:
            print('Conexión realizada con servidor TLS')
            
            mensaje = 'conexión segura......\n'
            cliente.sendall(mensaje.encode('utf-8'))
            print("Mensaje enviado al servidor TLS")

except Exception as e:
    print(f"Error en el cliente: {e}")