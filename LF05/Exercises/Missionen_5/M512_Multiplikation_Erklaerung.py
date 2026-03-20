#Multiplikation
#
# Schreibe ein Programm, das ermittelt,
# wie viele ganzzahlige Multiplikator-Multiplikand-Kombinationen
# vom Produkt 8.420.000 es gibt,
# bei denen sowohl Multiplikator als auch Multiplikand
# kleiner als 10.000 sind.
#
# 1000*8420 und 8420*1000 ist nur eine Kombination.

# Wir definieren das Produkt, für das wir die Faktoren suchen wollen
produkt = 8420000  # Das Zielprodukt, das durch zwei Zahlen kleiner als 10.000 erreicht werden soll

# Wir setzen die obere Grenze für Multiplikator und Multiplikand
grenze = 10000  # Beide Zahlen sollen kleiner als 10.000 sein

# Wir erstellen ein leeres Set, um eindeutige Kombinationen zu speichern
kombinationen = set()  # Ein Set speichert nur einzigartige Werte (keine Duplikate)

try:
    # Wir durchlaufen alle möglichen Werte für den ersten Faktor (a)
    for a in range(1, grenze):  # Von 1 bis 9999
        if produkt % a == 0:  # Prüfen, ob a ein Teiler von produkt ist
            b = produkt // a  # Wenn ja, berechne den zweiten Faktor b
            if b < grenze:  # Nur wenn auch b kleiner als 10.000 ist
                # Wir sortieren das Paar (a, b), damit (1000, 8420) und (8420, 1000) gleich behandelt werden
                # sorted((a, b)) gibt eine Liste zurück, z. B. [1000, 8420]
                # tuple(...) wandelt diese Liste in ein Tupel um: (1000, 8420)
                # Das Tupel wird dann dem Set hinzugefügt
                kombinationen.add(tuple(sorted((a, b))))

    # Wenn alles durchgelaufen ist, geben wir die Anzahl der eindeutigen Kombinationen aus
    print(f"Es gibt {len(kombinationen)} eindeutige Kombinationen:")

    # Wir geben jede Kombination schön sortiert aus
    for kombi in sorted(kombinationen):  # sortiert für bessere Lesbarkeit
        print(kombi)

# Falls ein Fehler auftritt, z. B. Division durch Null (hier unwahrscheinlich), wird er abgefangen
except ZeroDivisionError:
    print("Fehler: Division durch Null ist nicht erlaubt.")

# Falls ein ungültiger Wert verwendet wird (z. B. bei Benutzereingaben), wird das hier abgefangen
except ValueError:
    print("Fehler: Ungültiger Wert.")

# Allgemeiner Fehlerfänger für alle anderen unerwarteten Fehler
except Exception as e:
    print(f"Ein unerwarteter Fehler ist aufgetreten: {e}")

