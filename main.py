def menu():
    print("--- MENÚ ---")
    print("1. Saludar")
    print("2. Salir")
    opcion = input("Seleccione una opcion: ")
    return opcion

while True:
    chice =menu()
    if chice == "1":
        print("¡Hola! Estas usando una CLI en Python.")
    elif chice == "2":
        break
    else:
        print("Opcion invalida.")
