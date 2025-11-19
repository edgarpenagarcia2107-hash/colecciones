texto = "hola mundo hola"
palabras = texto.split()
conteo = {}

for p in palabras:
    conteo[p] = conteo.get(p, 0) + 1

print(conteo)