from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization

# 1. Generaramos  claves RSA
clave_privada = rsa.generate_private_key(public_exponent=65537, key_size=2048)
clave_publica = clave_privada.public_key()

# 2. Firmar un archivo/mensaje
mensaje = b"Contrato oficial"
firma = clave_privada.sign(
    mensaje,
    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
    hashes.SHA256()
)
print("Archivo firmado correctamente.")
# 3. Verificar la firma
try:
    # Si cambiamos 'mensaje' por otro dato, lanzará InvalidSignature (descomentar la siguiente linea para prueba)
    #mensaje = b"contrato"
    clave_publica.verify(
        firma,
        mensaje, 
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256()
    )
    print("La firma es VALIDA. No repudio garantizado.")
except Exception:
    print("La firma es INVALIDA. El documento no es original.")