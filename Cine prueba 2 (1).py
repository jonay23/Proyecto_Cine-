import random

# =========================
# VARIABLES
# =========================

personas = {}
reservas = {}

salaCine = [
    [1, 2, 3, 4, 5, 6, 7, 8],
    [9, 10, 11, 12, 13, 14, 15, 16],
    [17, 18, 19, 20, 21, 22, 23, 24],
    [25, 26, 27, 28, 29, 30, 31, 32],
    [33, 34, 35, 36, 37, 38, 39, 40]
]

# Asientos ocupados aleatoriamente
for i in range(5):

    fila = random.randint(0, 4)
    columna = random.randint(0, 7)

    salaCine[fila][columna] = "X"


# =========================
# MENU INICIAL
# =========================

mensaje = """
====================================
 BIENVENIDO A LA RESERVA DE CINE
====================================

1. Crear cliente
2. Listar clientes
3. Modificar cliente
4. Eliminar cliente
5. Reservar asientos
6. Modificar reserva
7. Eliminar reserva
8. Listar reservas
9. Imprimir sala
10. Salir
"""

print(mensaje)


# =========================
# FUNCIONES CLIENTES
# =========================

def crear_cliente():

    nombre = input("Nombre: ")
    edad = input("Edad: ")
    rut = input("Rut: ")

    for datos in personas.values():

        if datos["Rut"] == rut:
            print("Ya existe un cliente con ese RUT")
            return

    telefono = input("Telefono: ")
    correo = input("Correo: ")

    vigencia = input("Vigencia (v/n): ")

    while vigencia != "v" and vigencia != "n":
        vigencia = input("Ingrese solamente v o n: ")

    personas[nombre] = {
        "Edad": edad,
        "Rut": rut,
        "Telefono": telefono,
        "Correo": correo,
        "Vigencia": vigencia
    }

    print("Cliente creado correctamente")


def listar_clientes():

    if len(personas) == 0:
        print("No hay clientes registrados")
        return

    print("\n===== LISTA DE CLIENTES =====")

    for nombre, datos in personas.items():

        print(f"""
Nombre: {nombre}
Edad: {datos["Edad"]}
RUT: {datos["Rut"]}
Telefono: {datos["Telefono"]}
Correo: {datos["Correo"]}
Vigencia: {datos["Vigencia"]}
""")


def modificar_cliente():

    rut_buscar = input("Ingrese RUT del cliente: ")

    encontrado = False

    for nombre, datos in personas.items():

        if datos["Rut"] == rut_buscar:

            encontrado = True

            nuevo_nombre = input("Nuevo nombre: ")
            nueva_edad = input("Nueva edad: ")
            nuevo_telefono = input("Nuevo telefono: ")
            nuevo_correo = input("Nuevo correo: ")

            nueva_vigencia = input("Vigencia (v/n): ")

            while nueva_vigencia != "v" and nueva_vigencia != "n":
                nueva_vigencia = input("Ingrese solamente v o n: ")

            del personas[nombre]

            personas[nuevo_nombre] = {
                "Edad": nueva_edad,
                "Rut": rut_buscar,
                "Telefono": nuevo_telefono,
                "Correo": nuevo_correo,
                "Vigencia": nueva_vigencia
            }

            print("Cliente modificado correctamente")
            break

    if not encontrado:
        print("Cliente no encontrado")


def eliminar_cliente():

    nombre = input("Ingrese nombre del cliente a eliminar: ")

    if nombre in personas:

        del personas[nombre]

        if nombre in reservas:
            del reservas[nombre]

        print("Cliente eliminado correctamente")

    else:
        print("Cliente no encontrado")


# =========================
# FUNCIONES RESERVAS
# =========================

def imprimir_sala():

    print("\n======= SALA DE CINE =======")

    for fila in salaCine:
        print(fila)


def reservar_asiento():

    nombre = input("Ingrese nombre del cliente: ")

    if nombre not in personas:
        print("Cliente no existe")
        return

    if nombre in reservas:
        print("El cliente ya tiene una reserva")
        return

    imprimir_sala()

    asiento = int(input("Ingrese número de asiento: "))

    encontrado = False

    for fila in range(len(salaCine)):
        for columna in range(len(salaCine[fila])):

            if salaCine[fila][columna] == asiento:

                salaCine[fila][columna] = "X"

                reservas[nombre] = asiento

                encontrado = True

                print("Reserva realizada correctamente")

    if not encontrado:
        print("Asiento no disponible")


def modificar_reserva():

    nombre = input("Ingrese nombre del cliente: ")

    if nombre not in reservas:
        print("El cliente no tiene reserva")
        return

    asiento_actual = reservas[nombre]

    for fila in range(len(salaCine)):
        for columna in range(len(salaCine[fila])):

            numero = fila * 8 + columna + 1

            if numero == asiento_actual:
                salaCine[fila][columna] = numero

    imprimir_sala()

    nuevo_asiento = int(input("Ingrese nuevo asiento: "))

    encontrado = False

    for fila in range(len(salaCine)):
        for columna in range(len(salaCine[fila])):

            if salaCine[fila][columna] == nuevo_asiento:

                salaCine[fila][columna] = "X"

                reservas[nombre] = nuevo_asiento

                encontrado = True

                print("Reserva modificada correctamente")

    if not encontrado:
        print("Asiento no disponible")


def eliminar_reserva():

    nombre = input("Ingrese nombre del cliente: ")

    if nombre not in reservas:
        print("Reserva no encontrada")
        return

    asiento = reservas[nombre]

    for fila in range(len(salaCine)):
        for columna in range(len(salaCine[fila])):

            numero = fila * 8 + columna + 1

            if numero == asiento:
                salaCine[fila][columna] = numero

    del reservas[nombre]

    print("Reserva eliminada correctamente")


def listar_reservas():

    if len(reservas) == 0:
        print("No existen reservas")
        return

    print("\n===== LISTA DE RESERVAS =====")

    for nombre, asiento in reservas.items():
        print(nombre, "-> Asiento", asiento)


# =========================
# MENU PRINCIPAL
# =========================

while True:

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        crear_cliente()

    elif opcion == "2":
        listar_clientes()

    elif opcion == "3":
        modificar_cliente()

    elif opcion == "4":
        eliminar_cliente()

    elif opcion == "5":
        reservar_asiento()

    elif opcion == "6":
        modificar_reserva()

    elif opcion == "7":
        eliminar_reserva()

    elif opcion == "8":
        listar_reservas()

    elif opcion == "9":
        imprimir_sala()

    elif opcion == "10":
        print("Gracias por utilizar el sistema")
        break

    else:
        print("Opción inválida")