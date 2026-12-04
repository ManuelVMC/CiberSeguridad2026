import socket
HOST = '192.168.12.10'
PUERTO =400

def main():
    mensaje= input ("Ingrese el mensaje para el servidor: ")
    with socket.create_connection((HOST, PUERTO),timeout=(10)) as cliente:
        cliente.sendall((mensaje + '\n').encode('utf-8'))
    print(f"Mensaje enviado al servidor: {mensaje}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")