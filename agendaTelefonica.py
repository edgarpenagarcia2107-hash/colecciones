agenda = {}

while True:
    entrada = input("Nombre - Teléfono: ")
    if entrada.lower() == "fin":
        break
    nombre, telefono = entrada.split("-")
    agenda[nombre.strip()] = telefono.strip()

print(agenda)