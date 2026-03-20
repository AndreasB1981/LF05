#Multiplikation
#
# Schreibe ein Programm, das ermittelt,
# wie viele ganzzahlige Multiplikator-Multiplikand-Kombinationen
# vom Produkt 8.420.000 es gibt,
# bei denen sowohl Multiplikator als auch Multiplikand
# kleiner als 10.000 sind.
#
# 1000*8420 und 8420*1000 ist nur eine Kombination.


# Zielprodukt
target_product = 8420000

# Maximale Grenze für Multiplikator und Multiplikand
max_factor = 10000

# Zähler für eindeutige Kombinationen
count = 0

# Liste zur Speicherung der gültigen Paare
pairs = []

# Iteriere über mögliche Werte für den ersten Faktor
for a in range(1, max_factor):
    # Prüfe, ob target_product durch a teilbar ist
    if target_product % a == 0:
        b = target_product // a
        # Prüfe, ob b ebenfalls unter der Grenze liegt und a <= b (um Duplikate zu vermeiden)
        if b < max_factor and a <= b:
            count += 1
            pairs.append((a, b))

# Ausgabe der Anzahl der Kombinationen
print(f"Es gibt {count} eindeutige ganzzahlige Multiplikator-Multiplikand-Kombinationen für das Produkt {target_product}, bei denen beide Faktoren kleiner als {max_factor} sind.\n")

# Ausgabe der konkreten Zahlenpaare
print("Die gültigen Zahlenpaare sind:")
for a, b in pairs:
    print(f"{a} × {b} = {target_product}")
