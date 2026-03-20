# Zahlenpyramiden


# Schreibe eine While-Schleife, die folgendes Ergebnis ausgibt:
# 0
# 1 2
# 2 3 4
# 3 4 5 6
# 4 5 6 7 8
# 5 6 7 8 9 10
# 6 7 8 9 10 11 12
# 7 8 9 10 11 12 13 14
# 8 9 10 11 12 13 14 15 16


zeile = 0
while zeile <= 8:
    zahl = zeile
    ende = zeile + zeile
    while zahl <= ende:
        print(zahl, end=" ")
        zahl += 1
    print()
    zeile += 1

print(" ")
print("xxxxxxx")
print(" ")

# Schreibe eine While-Schleife, die eine rechtsbündige Pyramide ausgibt:
#         1
#       2 3
#     3 4 5
#   4 5 6 7
# 5 6 7 8 9



zeile = 1
while zeile <= 6:
    # Leerzeichen für die Rechtsbündigkeit
    print("  " * (6 - zeile), end="")
    # Zahlen ausgeben
    zahl = zeile-1
    count = 0
    while count < (1 * zeile - 1):
        print(zahl, end=" ")
        zahl += 1
        count += 1
    print()
    zeile += 1

print(" ")
print("xxxxxxx")
print(" ")

# Schreibe eine While-Schleife, die eine "Lücken-Pyramide" mit Platzhaltern ausgibt:
# 1 _ _ _ _
# 2 3 _ _ _
# 3 4 5 _ _
# 4 5 6 7 _
# 5 6 7 8 9


zeile = 1
while zeile <= 5:
    zahl = zeile
    spalte = 1
    while spalte <= 5:
        if spalte <= zeile:
            print(zahl, end=" ")
            zahl += 1
        else:
            print("_", end=" ")
        spalte += 1
    print()
    zeile += 1

print(" ")
print("xxxxxxx")
print(" ")

# Schreibe eine While-Schleife, die folgende "symmetrische Pyramide" mit Startwert 0 ausgibt:
#         0
#       1 2 1
#     2 3 4 3 2
#   3 4 5 6 5 4 3
# 4 5 6 7 8 7 6 5 4


zeile = 0
while zeile <= 4:
    # Einrückung für die Pyramidenform
    print("  " * (4 - zeile), end="")

    # Aufsteigende Zahlen
    zahl = zeile
    count = 0
    while count < zeile + 1:
        print(zahl, end=" ")
        zahl += 1
        count += 1

    # Absteigende Zahlen
    zahl -= 2
    count = 0
    while count < zeile:
        print(zahl, end=" ")
        zahl -= 1
        count += 1

    print()
    zeile += 1

print(" ")
print("xxxxxxx")
print(" ")

# Schreibe eine While-Schleife, die eine "absteigende" Zahlenpyramide mit ungeraden Zahlen erzeugt:
# 9 7 5 3 1
#   7 5 3 1
#     5 3 1
#       3 1
#         1


zeile = 0
while zeile < 5:
    # Einrückung für die Pyramidenform
    print("  " * zeile, end="")

    # Startwert für jede Zeile: 9 - 2 * zeile
    zahl = 9 - 2 * zeile
    while zahl >= 1:
        print(zahl, end=" ")
        zahl -= 2

    print()
    zeile += 1

print(" ")
print("xxxxxxx")
print(" ")

# Schreibe eine While-Schleife, die folgende Pyramide mit dem Boden OBEN ausgibt:
# 5 6 7 8 9
#  4 5 6 7
#   3 4 5
#    2 3
#     1



zeile = 0
while zeile < 5:
    # Einrückung für jede Zeile
    print("  " * zeile, end="")

    # Start- und Endwert der Zahlen in dieser Zeile
    start = 5 - zeile
    ende = 9

    zahl = start
    while zahl <= ende:
        print(zahl, end=" ")
        zahl += 1

    print()
    zeile += 1
