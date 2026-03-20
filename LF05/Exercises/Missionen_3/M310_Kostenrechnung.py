# Kostenberechnung
#
# Erstelle eine Funktion zur Kostenberechnung.
# Dieser werden Preis, Anzahl und Währung als Argument übergeben
# und sie soll daraus die Kosten berechnen und zurückgeben.
# Standardmäßig soll die Anzahl 100 betragen und die Währung Euro sein.
#  Die Rückgabe soll formatiert mit zwei Stellen hinter dem Komma erfolgen.
# import math
#
#
#
#
#
#
#
# # # Beispiel:
# # print(berechne_kosten(20, 20, "$"))  # 400,00 $
# # print(berechne_kosten(20, 50))       # 1000,00 €
# # print(berechne_kosten(20))           # 2000,00 €
# #
# # # Knobelaufgabe. Implementiere eine angepasste Lösung aus dem Internet:
# # print(berechne_kosten(20, "$"))      # 2000,00 $
#
# anzahl=100
# preis=160
#
#
# # gesamtkosten=anzahl*preis
# # print(gesamtkosten," €")
#
#
# gesamt = preis * anzahl
#
# print(f"{anzahl}x {preis} kosten insgesamt {gesamt:.2f} €")



#Lösung Sven

# def kostenberechnung(preis, anzahl=100, waehrung="€"):
#     if (isinstance(anzahl, int)):
#         kosten = float(preis * anzahl)
#         return str(f"{kosten:.2f} {waehrung}")
#     elif (isinstance(anzahl, str)):
#         waehrung = anzahl
#         anzahl = 100
#         kosten = float(preis * anzahl)
#         return str(f"{kosten:.2f} {waehrung}")
#
#
# print(kostenberechnung(20, 20, "$"))
# print(kostenberechnung(20, 50))
# print(kostenberechnung(20))
# print(kostenberechnung(20, "$"))


