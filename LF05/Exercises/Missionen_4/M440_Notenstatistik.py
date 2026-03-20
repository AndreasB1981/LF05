# Schreibe ein Python-Programm, das eine Liste von Schülernoten verarbeitet:
#
# Erstelle eine Liste noten mit folgenden Werten: [2, 3, 1, 4, 2, 5, 3].
#
# Gib alle Noten aus.
#
# Berechne und gib den Notendurchschnitt aus.
#
# Zähle, wie oft die Note 2 vorkommt.
#
# Sortiere die Liste aufsteigend und gib sie erneut aus.

import math

noten_liste = [2,3,1,4,2,5,3]
print(noten_liste)


durchschnitt = sum(noten_liste) / len(noten_liste)
print(f"Der Durchschnitt ist: {durchschnitt}" + " =", round(durchschnitt, 1))


anzahl = noten_liste.count(2)
print(f"Die Zahl 2 kommt {anzahl} Mal vor.")


noten_liste = [2,3,1,4,2,5,3]
noten_liste.sort()
print("Die Noten sortiert:",noten_liste)







