personas = {}
cantidad = int(input("Cantidad de Boletos"))
for i in range (cantidad):
    nombre=input("Nombre: ")
    edad=input("Edad: ")
    rut=input("rut: ")
    personas[nombre]={
        "edad": edad,
        "rut": rut 
    }


# BUSCAR PERSONA
buscar = input("¿Qué persona quieres buscar? ")

print(personas[buscar])

salaCine=[
[1, 2, 3, 4, 5, 6, 7, 8],
[9, 10, 11, 12, 13, 14, 15, 16],
[17, 18, 19, 20, 21, 22, 23, 24],
[25, 26, 27, 28, 29, 30, 31, 32],
[33, 34, 35, 36, 37, 38, 39, 40]
]
import random
for i in range(5):

    fila = random.randint(0, 4)
    columna = random.randint(0, 7)

    salaCine[fila][columna] = "X"

print("SALA DEL CINE")
for fila in salaCine:
    print(fila)

# Pedir asiento

contador = 0
while contador < cantidad:
    asiento = int(input("Ingrese el número de asiento: "))
    # Buscar y ocupar asiento
    for fila in range(len(salaCine)):
        for columna in range(len(salaCine[fila])):

            if salaCine[fila][columna] == asiento:
                salaCine[fila][columna] = "X"
                print("Asiento reservado")
                contador +=1

# Mostrar sala actualizada
print("\nSALA ACTUALIZADA")
for fila in salaCine:
    print(fila)