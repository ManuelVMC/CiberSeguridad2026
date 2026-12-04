import string


def encriptar():

    mensaje=input("Ingresa el mensaje: ")
    llave=input("Ingresa la llave: " )
    texto_encriptado=""
    for letra in mensaje:
        codigo_letra=ord(letra)
        nuevo_codigo= codigo_letra + int(llave)
        texto_encriptado += chr(nuevo_codigo)
    print(texto_encriptado)
encriptar()


def desencriptar():
    mensaje2 =input("Ingresa el mensaje: ")
    llave2=input("Ingresa la llave: " ) 
    texto_desencriptado=""
    
    for letra in mensaje2: 
        codigo_letra=ord(letra)
        nuevo_codigo= codigo_letra - int(llave2)
        texto_desencriptado += chr(nuevo_codigo)   

    print(texto_desencriptado)
desencriptar()