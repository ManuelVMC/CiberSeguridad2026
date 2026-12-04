import os
from cryptography.hazmat.primitives.ciphers  import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding


key_chacha = os.urandom(32)
nonce_chacha = os.urandom(16)
data = "Mensaje a encriptar"

cipher_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), mode=None)
cifrado_chacha = cipher_chacha.encryptor()
cifrado_chacha = cifrado_chacha.update(data.encode()) + cifrado_chacha.finalize()

dencriptador_chacha = cipher_chacha.decryptor()
dencriptado_chacha = dencriptador_chacha.update(cifrado_chacha) + dencriptador_chacha.finalize()



print ("llave")
print (key_chacha)
print ("cifrado")
print (cifrado_chacha)



print ("dencriptado")
print (dencriptado_chacha.decode())