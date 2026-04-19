import hmac
import hashlib

def demostracion_hmac():
    clave = b"clave_secreta"
    mensaje = b"mensaje secreto"

    #Generamos HMAC
    h = hmac.new(clave, mensaje, hashlib.sha256)
    mac_original = h.hexdigest()
    print(f"HMAC generado: {mac_original}")

    #Modificacion de mensaje
    mensaje_alterado = b"mensaje_secreto x"
    h_alterado = hmac.new(clave, mensaje_alterado, hashlib.sha256)

    if h_alterado.hexdigest() == mac_original:
        print("Mensaje autentico")
    else:
        print("Error: El mensaje fue manipulado o la clave es incorrecta")

if __name__ == "__main__":
    demostracion_hmac()