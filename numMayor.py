numeros = list(map(float, input("ingrese el numero separado de espacios -> ").split()))
prom = sum(numeros) / len(numeros)
mayores = [n for n in numeros if n > prom]

print("Promedio:", prom)
print("Mayores que el promedio:", mayores)