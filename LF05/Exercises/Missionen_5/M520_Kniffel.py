# Kniffel
#
# Verwende einen Zufallszahlengenerator,
# um Würfelergebnisse (1-6) zu simulieren.
# Werfe nun 5 Würfel und bilde die Augensumme.
# Spiele dieses Experiment 1000 Mal durch
# und ermittle, wie oft jede mögliche Augensumme
# (Minimum = 5, Maximum = 30) vorgekommen ist.
# Gib das Ergebnis wie unten grafisch aus.
#
# 05->
# 06->
# 07->xx
# 08->xxxxx
# 09->xxxxxxxxx
# 10->xxxxxxxxxxxxx
# 11->xxxxxxxxxxxxxxxxxxxxxxxxxxx
# 12->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 13->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 14->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 15->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 16->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 17->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 18->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 19->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 20->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 21->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 22->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 23->xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# 24->xxxxxxxxxxxxxxxx
# 25->xxxxxxxxxxxxxxxx
# 26->xxxxxxxxxxx
# 27->xxxxx
# 28->xx
# 29->xx
# 30->



import random
from collections import Counter

# Anzahl der Experimente
num_experiments = 1000

# Liste zur Speicherung der Augensummen
sums = []

# Simuliere 1000 Würfe mit jeweils 5 Würfeln
for _ in range(num_experiments):
    throw = [random.randint(1, 6) for _ in range(5)]
    total = sum(throw)
    sums.append(total)

# Zähle, wie oft jede Augensumme vorkommt
sum_counts = Counter(sums)

# Gib das Ergebnis grafisch aus
for value in range(5, 31):
    count = sum_counts.get(value, 0)
    print(f"{value:02d}->" + "x" * count)
