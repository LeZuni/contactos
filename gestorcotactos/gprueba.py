import json
import os

ARCHIVO = "contactos.json"

def cargar():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as f:
            return json.load(f)
    return []

def guardar(contactos):
    with open(ARCHIVO, "w") as f:
        json.dump(contactos, f, indent=4)

def agregar(contactos):
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    telefonos = []
    while True:
        tel = input("Teléfono: ")
        if tel == "":
            break
        telefonos.append(tel)
        break

    contacto = {
        "nombre": nombre,
        "correo": correo,
        "telefonos": telefonos,
    }

    contactos.append(contacto)
    guardar(contactos)
    print("Contacto guardado")

def buscar(contactos):
    nombre = input("Nombre a buscar: ")

    for c in contactos:
        if nombre.lower() in c["nombre"].lower():
            print(c)
            return

    print("No encontrado aprenda a escribir")

def eliminar(contactos):
    nombre = input("Nombre a eliminar: ")

    for c in contactos:
        if c["nombre"].lower() == nombre.lower():
            contactos.remove(c)
            guardar(contactos)
            print("Eliminado")
            return

    print("No Existe")

def mostrar(contactos):
    if not contactos:
        print("No hay contactos")
        return

    for c in contactos:
        print("\nNombre:", c["nombre"])
        print("Correo:", c["correo"])
        print("Teléfonos:", ", ".join(c["telefonos"]))

def menu():
    contactos = cargar()

    while True:
        print("==========Bienvenido============")
        print("\n1. Agregar contactos")
        print("2. Eliminar contacto")
        print("3. Buscar contacto")
        print("4. Mostrar contactos")
        print("5. Salir")

        opcion = input("Eliga una opción: ")
        print("opcion:", opcion)

        if opcion == "1":
            agregar(contactos)
        elif opcion == "2":
            eliminar(contactos)
        elif opcion == "3":
            buscar(contactos)
        elif opcion == "4":
            mostrar(contactos)
        elif opcion == "5":
            print("Vuelva pronto")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    menu()

