# Gib alle Produkte mit Preis formatiert aus.
# Beispiel: "Apfel kostet 0.50 €"
#
# Berechne die Gesamtsumme aller Produkte.
#
# Gib das teuerste Produkt extra aus.
# Beispiel: "Das teuerste Produkt ist Käse mit 2.80 €"

produkte = [("Apfel", 0.50), ("Brot", 1.20), ("Käse", 2.80), ("Milch", 1.00)]
print(produkte)

for name, preis in produkte:
    print(f"{name} kostet {preis:.2f} €")

gesamtsumme = sum(preis for _, preis in produkte)
print(f"\nDie Gesamtsumme aller Produkte beträgt {gesamtsumme:.2f} €")

teuerstes_produkt = max(produkte, key=lambda x: x[1])
print(f"Das teuerste Produkt ist {teuerstes_produkt[0]} mit {teuerstes_produkt[1]:.2f} €")
