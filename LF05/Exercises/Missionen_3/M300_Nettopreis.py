# Nettopreis
#
# Schreibe Funktionen zum Berechnen des Nettopreises.
# Der Funktion soll der Bruttopreis übergeben werden
# und sie soll den Nettopreis zurückgeben.
# Der Mehrwertsteuersatz soll als zweiter Parameter
# übergeben werden können.
# Der Standardwert des Mehrwertsteuersatzes soll 19 sein.
# Der Algorithmus zum Berechnen des Nettopreises soll nur in einer Funktion vorkommen.




# Beispiel:
# print(berechne_netto_preis(116, 16))  # 100.0
# print(berechne_netto_preis(brutto=116, steuersatz=16))  # 100.0
# print(berechne_netto_preis(119))      # 100.0

#Eigener Lösungsweg

# bruttopreis= 595
# steuersatz= 19
# nettopreis= bruttopreis /(100+steuersatz)*100
#
#
# print("Der Nettopreis ist")
# print(nettopreis)


def kostenberechnung(preis, anzahl=100, waehrung="€"):
    kosten = float(preis * anzahl)
    return str(f"{kosten:.2f} {waehrung}")


print(kostenberechnung(20, 20, "$"))
print(kostenberechnung(20, 50))
print(kostenberechnung(20))