# Manual de usuario: prácticas de ciberseguridad

**Carpeta documentada:** `ciber`  
**Fecha de revisión:** 2 de diciembre de 2026  
**Propósito:** explicar las prácticas y los archivos incluidos, cómo utilizarlos, qué módulos importan y qué evidencia se observó.

> Este manual describe el contenido que existe en la carpeta. No se modificaron los programas originales. Algunas prácticas son demostraciones didácticas y otras no pueden ejecutarse correctamente tal como están: los impedimentos se detallan en su sección.

## 1. Mapa general

| Carpeta o archivo | Práctica / función |
|---|---|
| `Certificado` | Crear un par RSA y un certificado X.509 autofirmado; cliente y servidor TLS. |
| `proyecto/carpeta` | Calcular hashes SHA-1/SHA-256 y probar cifrado AES-CBC y ChaCha20. |
| `proyecto/Servidor` | Intercambio de una línea de texto por sockets TCP sin cifrado. |
| `proyecto/Generacion de llaves` | Crear llaves RSA y configurar una segunda práctica TLS con certificados. |
| `proyecto/FLASK` | Interfaz web para firmar archivos y verificar si fueron modificados. |
| `proyecto/archivo.txt` | Esquema de base de datos PostgreSQL. |
| `proyecto/archivo2.py`, `proyecto/archivos.py` | Ejercicios sencillos de impresión y suma; están guardados en UTF-16 y Python no los ejecuta tal cual. |
| `proyciberseguridadAzucena` | Ejercicios introductorios de operaciones, `math` y una suma incompleta. |
| `proyciberseguridadAzucena/CiberseguridadATA/package.json` | Declara Express como dependencia, pero no hay una aplicación JavaScript propia en esa carpeta. |
| `tema2/proyciberseguridadAzucena` | Directorio presente sin archivos. |

`node_modules` contiene dependencias instaladas de terceros; no es código de las prácticas y no se describe paquete por paquete. `proyecto/Generacion de llaves.rar` es un archivo comprimido; no se extrajo ni se incluyó su contenido en este manual.

## 2. Requisitos y precauciones antes de comenzar

- Python 3 para las prácticas Python. Las bibliotecas externas usadas son `cryptography`, `Flask` y `rsa`; `socket`, `ssl`, `hashlib`, `os`, `math`, `datetime` e `ipaddress` pertenecen a la biblioteca estándar.
- Node.js/npm solamente sería necesario si se añade una aplicación JavaScript a `CiberseguridadATA`; su `package.json` declara Express.
- Las direcciones `192.168.12.3` y `192.168.12.10` son valores de ejemplo de una red privada. Para que cliente y servidor se comuniquen, deben configurarse con las direcciones reales de los equipos y el mismo puerto.
- No publiques ni adjuntes `private.pem` ni `llave.key`. Son archivos de clave privada presentes en las carpetas de prácticas. Las capturas de pantalla nunca deben mostrar su contenido.
- Las dos prácticas TLS desactivan la validación del certificado en el cliente. Eso permite una demostración, pero no autentica al servidor y no debe usarse en una conexión real.
- Las aplicaciones web de Flask se ejecutan con `debug=True`; limita su uso a un entorno local de pruebas.
- No ejecutes generadores de llaves encima de las carpetas originales sin respaldo: escriben archivos PEM y pueden reemplazar los existentes.

Si hace falta instalar las bibliotecas Python externas, ejecuta:

```powershell
python -m pip install cryptography Flask rsa
```

## 3. Hashes: `proyecto/carpeta/Funcioneshas.py`

### Qué hace

Calcula el resumen SHA-1 y SHA-256 del texto fijo `prueba de hash`, y el SHA-256 del archivo binario `pelota.jpg`. Un hash sirve para comparar integridad: un cambio en el archivo normalmente produce un resumen distinto. **No cifra ni permite recuperar el contenido.**

### Imports y componentes

- `hashlib`: implementa los algoritmos hash.
- `texto.encode('UTF-8')`: transforma el texto en bytes antes de calcular el resumen.
- `open(..., 'rb')`: lee la imagen como bytes sin alterar su contenido.

### Uso y evidencia observada

Desde la carpeta raíz `ciber`, ejecuta:

```powershell
python .\proyecto\carpeta\Funcioneshas.py
```

Resultado observado en esta revisión:

```text
Texto Original: prueba de hash
Hash SHA1: b1fae0b029e305ae36603cdeeef7c69d6ab5b8ca
Hash SHA256: 41be0a65bc197ec39c5d3b5862ae29606578e0b32672246af8e99ac4ec60a6ac
Hash SHA256 de la imagen: 485705d6c43f6e9f362809e85337986a8f815eafea5edf3277bc3642e04b0d25
```

El hash de la imagen corresponde a los bytes de `proyecto/carpeta/pelota.jpg`; cambiar la imagen cambia ese resultado. SHA-1 se conserva como comparación didáctica, no como recomendación para seguridad nueva.

## 4. Cifrado simétrico: AES y ChaCha20

Ambos programas usan la biblioteca `cryptography`, generan una clave aleatoria en memoria y cifran y descifran el texto `Mensaje a encriptar`. No guardan la clave ni el texto cifrado como archivos.

### AES-CBC: `proyecto/carpeta/SimetricoAES.py`

- `os.urandom(32)`: produce una clave AES de 32 bytes.
- `Cipher`, `algorithms`, `modes`: construyen AES en modo CBC con un IV aleatorio de 16 bytes.
- `padding.ANSIX923(128)`: completa el texto para que su longitud sea múltiplo del bloque.
- La última sección descifra y quita el relleno; el texto recuperado debe coincidir con el original.

**Evidencia observada:** se ejecutó el cifrado/descifrado en memoria y el texto recuperado coincidió con el original.

### ChaCha20: `proyecto/carpeta/Simetrico.chacha.py`

- `os.urandom(32)` y `os.urandom(16)`: generan una clave y un nonce para el ChaCha20 de `cryptography`.
- `Cipher` y `algorithms.ChaCha20`: crean el cifrador de flujo.
- `padding` y `modes` están importados, pero no se utilizan.
- El script imprime la clave y el texto cifrado por consola: evita incluir la clave en capturas o compartir la salida completa.

**Evidencia observada:** se ejecutó el cifrado/descifrado en memoria de forma controlada, suprimiendo la impresión de la clave; el texto recuperado coincidió con el original.

### Limitaciones de seguridad

Son demostraciones de ida y vuelta, no herramientas de cifrado de archivos para producción. AES-CBC no autentica el mensaje y el IV no se guarda para una posterior recuperación independiente. ChaCha20 sin un modo autenticado tampoco detecta modificaciones. Para sistemas reales se debe emplear cifrado autenticado (por ejemplo, AES-GCM o ChaCha20-Poly1305) y gestionar claves/nonces correctamente.

## 5. Comunicación TCP sin TLS: `proyecto/Servidor`

### Componentes e imports

- `servidor.py` importa `socket`, crea un socket TCP, espera un cliente, lee una línea UTF-8 y la muestra.
- `cliente.py` importa `socket`, pide un mensaje y lo envía como una línea terminada en salto de línea.

### Uso previsto

En una práctica TCP, primero se inicia el servidor en una terminal y luego el cliente en otra. La transmisión actual es texto sin cifrar: debe usarse solo con mensajes de prueba.

### Problemas detectados antes de usarla

- El servidor escucha en `192.168.12.3:4000`.
- El cliente intenta conectarse a `192.168.12.10:400`.
- La IP y el puerto no coinciden, por lo que estos dos archivos no se conectan entre sí con su configuración actual. Corrige de forma coordinada los valores para usar una IP accesible y un único puerto.
- El servidor acepta una conexión y termina después de recibir una línea.

No se ejecutó una conexión de red, porque con esos valores distintos la práctica no tendría una pareja compatible y podría bloquearse esperando una conexión.

## 6. Creación de llaves y TLS en `Certificado`

### `Certificado/certificado.py`

Genera un par RSA de 2048 bits y un certificado X.509 autofirmado. El nombre común es `panquecito.com`, el certificado incluye la IP `192.168.12.3` como SAN y se firma con SHA-256. Su vigencia configurada es de 365 días.

**Imports:** `rsa`, `serialization`, `hashes`, `x509` y `NameOID` de `cryptography`; `datetime` para las fechas e `ipaddress` para la dirección SAN.

Al ejecutarlo, crea/reemplaza `private.pem`, `public.pem` y `certificado.pem` en el directorio de trabajo. El código de generación está al nivel principal del archivo, por lo que se ejecuta al iniciar el script. Para probarlo, utiliza una copia en una carpeta temporal; no sobrescribas las claves existentes.

### `Certificado/servudirtls.py` y `Certificado/cliente.py`

- Ambos importan `socket` y `ssl`.
- El servidor carga `certificado.pem` y `private.pem`, escucha en `192.168.12.3:4000`, acepta una conexión TLS, recibe el mensaje y envía `Servidor TLS responde: OK`.
- El cliente intenta conectar a `192.168.12.10:4000`, envía `conexión segura......` y no lee la respuesta del servidor.

### Condiciones y limitaciones

1. La IP del servidor (`.3`) y la IP a la que conecta el cliente (`.10`) no coinciden. Ajusta la dirección del cliente a la del servidor si ambos están en la misma red.
2. El cliente fija `verify_mode = ssl.CERT_NONE` y desactiva `check_hostname`; el canal usa TLS, pero el cliente no verifica quién está al otro extremo.
3. La evidencia disponible en disco es el certificado y las llaves existentes. No se generaron llaves nuevas ni se hizo una conexión de red durante esta revisión.

## 7. Segunda práctica de llaves y TLS: `proyecto/Generacion de llaves`

### Archivos

- `llaves.py`: importa `rsa` y genera llaves RSA con `rsa.newkeys(2024)`, guardándolas como `public.pem` y `private.pem` en el directorio actual. Si se ejecuta desde esta carpeta, puede reemplazar las llaves que ya están allí.
- `cliente.py`: usa `socket` y `ssl`, conecta a `192.168.12.10:4000`, desactiva validación del certificado y envía una línea.
- `servudirtls.py`: usa `socket` y `ssl`, escucha en `192.168.12.3:4000` y carga `certificado.pem` y `llave.key`.
- `certificado.crt`, `llave.key`, `private.pem`, `public.pem`: materiales de certificado y llaves. No mostrar ni compartir las claves privadas.
- `openssl.cnf`: configuración de solicitud de certificado; define el nombre `localhost` y SAN para `localhost` y `127.0.0.1`.
- `Generacion de llaves.rar` (en `proyecto`): archivo comprimido relacionado; no se extrajo.

### Bloqueos para ejecutar el TLS tal como está

- En esta carpeta existe `certificado.crt`, pero `servudirtls.py` intenta cargar `certificado.pem`; falta el nombre de archivo que espera el código.
- El servidor usa la IP `.3`, mientras el cliente conecta a `.10`.
- La configuración OpenSSL describe `localhost`/`127.0.0.1`, no `.3`/`.10`. Además, el cliente no valida el certificado, por lo que no demuestra una autenticación efectiva.
- El cliente no lee la respuesta que el servidor envía.

Por estas diferencias, no se inició el servidor TLS. Para que la demostración sea coherente, hay que alinear el archivo de certificado, la clave que le corresponde, el SAN, la IP/hostname y la validación del cliente. No se debe cambiar ni publicar una clave privada como atajo.

## 8. Firma digital de archivos con Flask: `proyecto/FLASK`

### Función

La aplicación ofrece una página para seleccionar un archivo, firmarlo y verificarlo:

- `app.py` genera un par RSA de 2048 bits en memoria al iniciar la aplicación.
- `POST /sign` recibe el archivo y crea una firma RSA-PSS con SHA-256; devuelve el texto legible (o una nota para binarios) y la firma codificada en Base64.
- `POST /verify` recibe el archivo y la firma; informa si la firma es válida o si el archivo fue alterado.
- `GET /` muestra la interfaz `templates/index.html`.
- La firma se guarda en una variable JavaScript de la página y, por tanto, se pierde al recargarla. En la interfaz primero se pulsa **Firmar Documento** y luego **Verificar Archivo**.

### Imports y módulos

- `base64`: representa la firma binaria como texto.
- `Flask`, `render_template`, `request`, `jsonify`: servidor web, plantilla, formularios y respuestas JSON.
- `rsa`, `padding`, `hashes` de `cryptography`: llaves RSA y algoritmo RSA-PSS/SHA-256.
- `InvalidSignature`: distingue la firma inválida de otros errores.
- `index.html`: formulario, botones, paneles de resultados y llamadas `fetch` a `/sign` y `/verify`.

### Cómo usar en el equipo local

Desde la raíz `ciber`, instala dependencias si faltan y ejecuta:

```powershell
python -m pip install Flask cryptography
python .\proyecto\FLASK\app.py
```

Abre `http://127.0.0.1:5000`, selecciona un archivo de prueba y pulsa **Firmar Documento**. Después pulsa **Verificar Archivo** con el mismo archivo. Para comprobar la detección de alteración, firma primero y luego selecciona un archivo cuyo contenido haya cambiado.

### Evidencia funcional observada

Se usó el cliente de pruebas local de Flask (sin exponer la aplicación en la red). Se firmó el texto `Evidencia de prueba`; la verificación del mismo texto pasó y la de `Evidencia alterada` fue marcada como modificada:

```text
POST /sign: 200 | firma creada: True
POST /verify original: 200 | tampered: False | firma válida
POST /verify modificado: 200 | tampered: True | documento alterado
```

### Limitaciones

La llave se regenera en cada arranque, así que las firmas anteriores dejan de poder verificarse después de reiniciar. La interfaz mantiene la firma solo en memoria de la página. `debug=True` es únicamente para desarrollo local. La práctica no implementa persistencia de llaves, límites de tamaño ni almacenamiento seguro de firmas.

## 9. Ejercicios introductorios de Python

### `proyciberseguridadAzucena/proyciberseguridad`

- `apy.py`: importa `math`; muestra la raíz cuadrada de 16 y el factorial de 5.
- `proyecto.py`: operaciones aritméticas y resultados de sumas/restas, sin imports.
- `README.md`: describe el repositorio como proyecto público para compartir código y colaborar.

**Evidencia observada de `apy.py`:**

```text
4.0
120
```

**Evidencia observada de `proyecto.py`:**

```text
6
10
```

Comandos desde la raíz:

```powershell
python .\proyciberseguridadAzucena\proyciberseguridad\apy.py
python .\proyciberseguridadAzucena\proyciberseguridad\proyecto.py
```

### `proyciberseguridadAzucena/CiberseguridadATA`

- `app.py`: importa `math`, muestra el módulo y `factorial(16)`, y asigna dos variables sin mostrarlas.
- `proyecto.py`: operaciones aritméticas; muestra 6, 3 y 10.
- `suma.py`: pretende definir una función `suma(a, b)` y pedir dos números, pero tiene errores de sintaxis (`;` donde debe ir `:` en las definiciones). No puede ejecutarse hasta corregirlos. Además, `input()` devuelve texto, así que una versión funcional tendría que convertir las entradas a números antes de sumarlas.
- `package.json`: declara `express` como dependencia; no hay archivo JavaScript de aplicación ni script `start` propio en la carpeta.
- `LICENSE`, `package-lock.json`, `node_modules`: licencia, dependencias fijadas e instalación local de paquetes.

**Evidencia observada de los ejercicios Python que sí ejecutan:**

```text
app.py: módulo math | factorial de 16 = 20922789888000
proyecto.py:
6
3
10
```

La verificación de sintaxis confirmó el error de `suma.py`; no se corrigió porque el objetivo de este trabajo es documentar las prácticas.

## 10. Archivos auxiliares de `proyecto`

- `proyecto/archivo.txt`: archivo de texto UTF-16 con sentencias SQL para un esquema PostgreSQL. Describe entidades como estado, municipio, colonia, calle, persona, cliente, departamento, cargo y funcionario, junto con claves y relaciones. No es un programa Python y no se ejecuta con `python`.
- `proyecto/archivo2.py`: contiene `print("Hola Mundo 2")`, pero está guardado en UTF-16. Python lo reporta como código no UTF-8 y no lo ejecuta tal cual.
- `proyecto/archivos.py`: contiene dos impresiones y una suma (`20 + 30`), pero también está guardado en UTF-16 y Python lo rechaza tal cual.
- `proyecto/proyecto.py` y `proyecto/ejemplo2.py`: están vacíos.
- `proyecto/FLASK/Criptografia ssl`: carpeta sin archivos.
- `proyecto/Generacion de llaves.rar`: archivo comprimido; su contenido no se verificó.

La verificación de sintaxis se hizo leyendo los archivos, sin ejecutar programas ni escribir llaves; reportó `suma.py` con error de sintaxis y los dos archivos Python UTF-16 con error de codificación.

## 11. Evidencia y cómo preparar capturas para una entrega

Este manual incorpora evidencia textual obtenida al ejecutar localmente los ejemplos de hash, AES/ChaCha20, los ejercicios Python y pruebas controladas de las rutas Flask. **No se generaron capturas de pantalla** ni se ejecutaron los servidores de red/TLS, porque sus direcciones, puertos y nombres de certificado no coinciden.

Para complementar con capturas propias:

1. Captura la consola con el comando y el resultado del hash, o los ejercicios matemáticos.
2. En AES/ChaCha20, encuadra solo el texto de entrada y el resultado descifrado; oculta cualquier clave.
3. En Flask, captura primero el mensaje de firma válida y después el aviso de archivo alterado.
4. Para TLS/TCP, corrige primero las incompatibilidades indicadas y prueba únicamente con equipos/redes bajo tu control.
5. No incluyas `private.pem`, `llave.key`, contenido de claves, firmas de documentos sensibles ni datos personales.

## 12. Resumen de imports por archivo Python

| Archivo | Imports |
|---|---|
| `Certificado/certificado.py` | `cryptography` (`rsa`, `serialization`, `hashes`, `x509`, `NameOID`), `datetime`, `ipaddress` |
| `Certificado/cliente.py` | `socket`, `ssl` |
| `Certificado/servudirtls.py` | `socket`, `ssl` |
| `proyecto/Servidor/cliente.py` | `socket` |
| `proyecto/Servidor/servidor.py` | `socket` |
| `proyecto/carpeta/Funcioneshas.py` | `hashlib` |
| `proyecto/carpeta/SimetricoAES.py` | `os`, `cryptography` (`Cipher`, `algorithms`, `modes`, `padding`) |
| `proyecto/carpeta/Simetrico.chacha.py` | `os`, `cryptography` (`Cipher`, `algorithms`, `modes`, `padding`; algunos imports no se usan) |
| `proyecto/Generacion de llaves/llaves.py` | `rsa` |
| `proyecto/Generacion de llaves/cliente.py` | `socket`, `ssl` |
| `proyecto/Generacion de llaves/servudirtls.py` | `socket`, `ssl` |
| `proyecto/FLASK/app.py` | `base64`, `flask`, `cryptography` (`rsa`, `padding`, `hashes`, `InvalidSignature`) |
| `proyciberseguridadAzucena/proyciberseguridad/apy.py` | `math` |
| `proyciberseguridadAzucena/CiberseguridadATA/app.py` | `math` |
| `proyecto/archivo2.py`, `proyecto/archivos.py`, `proyecto/proyecto.py`, `proyecto/ejemplo2.py`, `proyciberseguridadAzucena/proyciberseguridad/proyecto.py`, `proyciberseguridadAzucena/CiberseguridadATA/proyecto.py`, `proyciberseguridadAzucena/CiberseguridadATA/suma.py` | No declaran imports propios |

