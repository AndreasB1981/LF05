# Quadratzahlen
#
# Schreibe ein Programm, das alle Quadratzahlen von natürlichen
# Zahlen (1, 2, 3, ...) ausgibt, die kleiner als 100 sind.
# (Die Quadratzahlen sollen kleiner 100 sein!)
#
# Zusatz: Gib auch die Anzahl der gefundenen Quadratzahlen aus.



# Liste zur Speicherung der Quadratzahlen
quadratzahlen = []

# Schleife über natürliche Zahlen
n = 1
while n**2 < 100:
    quadratzahlen.append(n**2)
    n += 1

# Ausgabe der Quadratzahlen
print("Quadratzahlen kleiner als 100:")
for q in quadratzahlen:
    print(q)

# Anzahl der Quadratzahlen
print(f"Anzahl der gefundenen Quadratzahlen: {len(quadratzahlen)}")
