import rsa

# Generar llaves
public_key, private_key = rsa.newkeys(2024)

# Guardar la llave pública
with open("public.pem", "wb") as f:
    f.write(public_key.save_pkcs1("PEM"))
# Guardar la llave privada
with open("private.pem", "wb") as f:
    f.write(private_key.save_pkcs1("PEM"))


