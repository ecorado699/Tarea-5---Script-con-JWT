import jwt
import time

# ==============================
# Ingreso de datos del estudiante
# ==============================
carnet = input("Ingrese su carnet: ")
nombre = input("Ingrese su nombre: ")
curso = input("Ingrese el curso: ")
seccion = input("Ingrese la sección: ")

# Tiempo de vida del token en segundos
tiempo_vida = int(input("Ingrese el tiempo de vida del token (en segundos): "))

# ==============================
# Crear payload
# ==============================
payload = {
    "carnet": carnet,
    "nombre": nombre,
    "curso": curso,
    "seccion": seccion,
    "exp": int(time.time()) + tiempo_vida
}

# ==============================
# Clave secreta y algoritmo
# ==============================
SECRET_KEY = "mi_clave_secreta"
ALGORITHM = "HS256"

# ==============================
# Crear JWT
# ==============================
token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
print("\n=== JWT Generado ===")
print(token)

print(f"\n⚠️ El token vencerá en {tiempo_vida} segundos.\n")

# ==============================
# Validar JWT
# ==============================
try:
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    print("✅ Token válido. Información decodificada:", decoded)
except jwt.ExpiredSignatureError:
    print("⛔ El token ha expirado.")
except jwt.InvalidTokenError:
    print("⛔ Token inválido.")

# ==============================
# Esperar a que expire
# ==============================
print("\nEsperando a que el token expire...")
time.sleep(5)  # esperamos un poco más que el tiempo de vida

print("\n=== Validación después de expirar ===")
try:
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    print("Información decodificada:", decoded)
except jwt.ExpiredSignatureError:
    print("⛔ El token ya está vencido.")
except jwt.InvalidTokenError:
    print("⛔ Token inválido.")
