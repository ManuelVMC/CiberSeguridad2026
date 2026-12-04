import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.read()

    contenido_limpio = contenido.lower()
    contenido_limpio = contenido_limpio.replace("\n", "")
    contenido_limpio = contenido_limpio.replace("\t", "")
    contenido_limpio = contenido_limpio.replace("é", "e")
    contenido_limpio = contenido_limpio.replace("á", "a")
    contenido_limpio = contenido_limpio.replace("í", "i")
    contenido_limpio = contenido_limpio.replace("ó", "o")
    contenido_limpio = contenido_limpio.replace("ú", "u")
    contenido_limpio = contenido_limpio.replace("%", "")
    contenido_limpio = contenido_limpio.replace("}", "")
    contenido_limpio = contenido_limpio.replace("{", "")
    contenido_limpio = contenido_limpio.replace("¶", "")
    contenido_limpio = contenido_limpio.replace("~", "")

    return contenido_limpio

def contar_letras(contenido_limpio):
    diccionario = {}
    if contenido_limpio is None:
        return None
    for letra in contenido_limpio:
        if letra in diccionario:
            diccionario[letra] += 1
        else:
            diccionario[letra] = 1
    return diccionario

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        return
    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())
    plt.bar(caracteres, valores)
    plt.xlabel("Letras")
    plt.ylabel("Frecuencia")
    plt.title("Distribución de Letras")
    plt.show()

def identifica_moda(frecuencias):
    max_frecuencia = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    return moda

def calcular_llaves(moda):
    llaves = {}
    for letra in moda:
        codigo = ord(letra)  # convierte la letra a su código ASCII
        llave_A = codigo - ord('A')
        llave_E = codigo - ord('E')
        llaves[letra] = {"llave_A": llave_A, "llave_E": llave_E}
    return llaves

if __name__ == "__main__":
    nombre_archivo = input("Ingresar el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo)
    print("Frecuencias de letras: ", frecuencias)
    graficar_frecuencias(frecuencias)
    moda = identifica_moda(frecuencias)
    print("La letra con mayor frecuencia es: ", moda)

    llaves = calcular_llaves(moda)
    print("Posibles llaves calculadas: ")
    for letra, valores in llaves.items():
        print(f"Letra: {letra} -> Llave con A: {valores['llave_A']}, Llave con E: {valores['llave_E']}")
