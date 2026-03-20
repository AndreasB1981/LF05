# Lottoziehung
#
# Schreibe ein Programm,
# das sechs verschiedene Lottozahlen (6 aus 49) zieht
# und in einem Tupel abspeichert.
# Gebe danach den Tupel aus

import random

lottozahlen = random.sample(range(1,50),6)
print(lottozahlen)

lotto_tupel = tuple(lottozahlen)
print(lotto_tupel)

