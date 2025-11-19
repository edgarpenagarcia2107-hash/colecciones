coord = (4, 6)
xmin, xmax = 0, 10
ymin, ymax = 0, 10

if xmin <= coord[0] <= xmax and ymin <= coord[1] <= ymax:
    print("Dentro del rango")
else:
    print("Fuera del rango")