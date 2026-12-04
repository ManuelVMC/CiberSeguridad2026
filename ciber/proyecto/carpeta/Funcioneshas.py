import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode('UTF-8')).hexdigest()
print("Texto Original:", texto)
print("Hash SHA1:", hash_fijo)

hash_fijo2 = hashlib.sha256(texto.encode('UTF-8')).hexdigest()
print("Hash SHA256:", hash_fijo2)

with open(r"C:\Users\user\Documents\TAREAS 2024 ZACAPOAXTLA\7Semestre\Ciber Seguridad\ciber\proyecto\carpeta\pelota.jpg", "rb") as file:
        pelota = file.read()
        hash_fijo3 = hashlib.sha256(pelota).hexdigest()
        print("Hash SHA256 de la imagen:", hash_fijo3)
