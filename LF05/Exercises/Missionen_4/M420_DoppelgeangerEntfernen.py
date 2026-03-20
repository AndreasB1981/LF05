# Doppelgänger entfernen
#
# Entferne die Doppelgänger aus einer Liste von Zahlen
# (z. B. aus [1, 2, 3, 2, 7, 3, 9]).
# Die Ergebnisliste soll aufsteigend sortiert sein.

def entferne_doppelgaenger(list_):
    return sorted(set(list_))

list_ = [1, 2, 3, 2, 8, 9, 5, 3, 7]
ergebnis = entferne_doppelgaenger(list_)
print(ergebnis)
