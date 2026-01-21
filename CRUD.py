notas = {}

def agregar(notas, titulo, contenido):
    notas[titulo] = contenido


def ver(notas):
    if not notas:
        print("No hay notas registradas.")
    else:
        for titulo, contenido in notas.items():
            print(f"Nota: {titulo} : {contenido}")

def modificar (notas):
    titulo = input("¿Qué nota desea editar?: ")
    if titulo in notas:
        nuevo_valor = float(input(f"Nuevo valor para '{titulo}': "))
        notas.update({titulo: nuevo_valor})
        print("Nota actualizada.")
    else:
        print("Esa nota no existe.")

def eliminar (notas):
    if not notas:
        print("No existen notas aun ")
    else: 
        titulo = input("Ingrese el titulo de la nota a borrar: ")
        if titulo in notas:
            notas.pop(titulo)
            print(f"Nota '{titulo}' eliminada.")
        else:
            print("La nota no existe.")


def menu():
    while True:
        print("\n--- MENU NOTAS ---")
        print("1.- AGREGAR NOTAS")
        print("2.- VER NOTAS")
        print("3.- EDITAR NOTA")
        print("4.- ELIMINAR NOTA")
        print("5.- SALIR")
        
        try:
            opcion = int(input("Ingrese una opcion :"))
        except ValueError:
            print("Error: Por favor ingrese un número.")
            continue

        match opcion:
            case 1:
                print("\n----- AGREGAR NOTAS -----")
                titulo = input("Ingrese el titulo de la nota: ")
                contenido = float(input("Ingrese el valor (0-10): "))
                agregar(notas, titulo, contenido)
                print("¡Nota guardada!")
            
            case 2:
                print("\n----- VER NOTAS -----")
                ver(notas)

            case 3:
                print("\n----- EDITAR NOTAS -----")
                if not notas:
                    print("Sin notas registradas")
                else :
                    modificar(notas)
            case 4:
                print("\n----- ELIMINAR NOTAS -----")
                eliminar(notas)
            case 5:
                print("SALIENDO....")
                break
            case _:
                print("Opcion invalida")


menu()