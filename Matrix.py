for number in range(1, 6):
    cosa = map(int, input.split)

elnumero = number + 1

if 1 in cosa:

 fila = number
 columna = cosa.index(1) + 1

distancia = abs(3 - fila) + abs(3 - columna)

print(distancia)