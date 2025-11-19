notas = {}
while True:
    entrada = input("Nombre:Nota (fin para terminar): ")
    if entrada.lower() == "fin":
        break
    nombre, nota = entrada.split(":")
    notas[nombre.strip()] = float(nota.strip())

promedio = sum(notas.values()) / len(notas)
print("Promedio general:", promedio)