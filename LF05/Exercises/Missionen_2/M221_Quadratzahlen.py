# Quadratzahlen
#
# Schreibe ein Programm, das alle Quadratzahlen von natürlichen
# Zahlen (1, 2, 3, ...) ausgibt, die kleiner als 100 sind.
# (Die Quadratzahlen sollen kleiner 100 sein!)
#
# Zusatz: Gib auch die Anzahl der gefundenen Quadratzahlen aus.

#von natürliche Zahlen (1, 2, 3...)

import math

natural_number = 1
# die kleiner sind als 100
breaker = 100
# Zusatz: Gib auch die Anzahl der gefundenen Quadratzahlen aus.
anzahl_gefundene = 0

quadratzahl = 1
while quadratzahl < breaker:
    quadratzahl = math.pow(natural_number, 2)
    print(quadratzahl)
    if (not quadratzahl>breaker):
        anzahl_gefundene += 1
