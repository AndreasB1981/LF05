#Multiplikation
#
# Schreibe ein Programm, das ermittelt,
# wie viele ganzzahlige Multiplikator-Multiplikand-Kombinationen
# vom Produkt 8.420.000 es gibt,
# bei denen sowohl Multiplikator als auch Multiplikand
# kleiner als 10.000 sind.
#
# 1000*8420 und 8420*1000 ist nur eine Kombination.


# Produkt, das untersucht wird
produkt = 8420000

# Grenze für Multiplikator und Multiplikand
grenze = 10000

# Set zur Speicherung eindeutiger Kombinationen
kombinationen = set()

# Schleife über mögliche Werte für a
for a in range(1, grenze):
    if produkt % a == 0:
        b = produkt // a
        if b < grenze:
            # Sortierte Tupel speichern, um Duplikate wie (a, b) und (b, a) zu vermeiden
            kombinationen.add(tuple(sorted((a, b))))

# Ausgabe der Ergebnisse
print(f"Es gibt {len(kombinationen)} eindeutige Kombinationen:")
for kombi in sorted(kombinationen):
    print(kombi)