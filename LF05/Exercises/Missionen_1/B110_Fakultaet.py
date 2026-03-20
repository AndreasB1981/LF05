# Fakultät
# Schreibe ein Programm, das ermittelt, welche Zahl möglichst groß ist,
# ohne dass ihre Fakultät über 1.000.000.000 ist.
# Gib zum Beweis auch alle kleineren Fakultäten aus.
# Hinweis: Fakultät von 5 (Kurzschreibweise: 5!): 1 * 2 * 3 * 4 * 5 = 120
from multiprocessing.spawn import import_main_path

import math

# Grenze für die Fakultät
limit = 1_000_000_000

# Startwerte
n = 1
fakultaet = 1

# Liste zur Speicherung der Ergebnisse
fakultaeten = [(n, fakultaet)]

# Berechnung der Fakultäten
while True:
    n += 1
    fakultaet *= n
    if fakultaet > limit:
        break
    fakultaeten.append((n, fakultaet))

# Ausgabe
print(f"Die größte Zahl, deren Fakultät ≤ {limit} ist: {fakultaeten[-1][0]}")
print("Fakultäten bis zu dieser Zahl:")
for zahl, wert in fakultaeten:
    print(f"{zahl}! = {wert}")
