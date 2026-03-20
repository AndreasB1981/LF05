
import random

# Zähler für die Anzahl der Würfe
anzahl_wuerfe = 0

# Solange keine 6 gewürfelt wurde
while True:
    wurf = random.randint(1, 6)  # Würfelwurf (Zahl zwischen 1 und 6)
    anzahl_wuerfe += 1
    print(f"Wurf {anzahl_wuerfe}: {wurf}")

    if wurf == 6:
        break
