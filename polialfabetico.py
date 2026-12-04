def encriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado

#agregar el menu de descriptamiento
def desencriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado


#agregar un meno para que sea las opciones 
#1-Encriptar
#2-Descriptar
#3-salir
def menu():
    while True:
        print("Seleccione una opción:")
        print("1. - Encriptar Masizo")
        print("2. - Desencriptar Masizo")
        print("3. - Salir")
        opcion = input("¿Que opcion desea realizar?: ")

        if opcion == "1":
            texto = input("Ingrese el texto a encriptar: ")
            clave = input("Ingrese la clave: ")
            resultado = encriptar(texto, clave)
            print(f"Texto encriptado: {resultado}")
        elif opcion == "2":
            texto = input("Ingrese el texto a desencriptar: ")
            clave = input("Ingrese la clave: ")
            resultado = desencriptar(texto, clave)
            print(f"Texto desencriptado: {resultado}")
        elif opcion == "3":
            print("hasta luegito")
            break
        else:
            print("Opción no válida. Por favor, intente nuevamente.")
if __name__ == "__main__":
    menu()

