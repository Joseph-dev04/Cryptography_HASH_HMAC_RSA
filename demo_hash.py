import hashlib

def gestionar_hash():
    archivo = "crypto.txt"

    with open(archivo, "w") as f:
        f.write("Mensaje secreto")
    
    #Calculo SHA-256 inicial
    with open(archivo, "rb") as f:
        hash_inicial = hashlib.sha256(f.read()).hexdigest()
    print(f"Hash original: {hash_inicial}")

    #Modificamos el archivo, para comprobar la variacion
    with open(archivo, "a") as f:
        f.write(" ")
    
    with open(archivo, "rb") as f:
        hash_final = hashlib.sha256(f.read()).hexdigest()
    print(f"Hash final: {hash_final}")

    if hash_inicial != hash_final:
        print("¡Alerta! El archivo ha sido alterado")

if __name__ == "__main__":
    gestionar_hash()