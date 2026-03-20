#
#
# def gruessen():
#     print("Hallo Welt!")
#
# #Methode
# gruessen()
#
# def gruesse_name(name):
#     print(f"Hallo {name}")
#
#
# #Methodenaufruf
# gruesse_name("Mario")
# gruesse_name("Andreas")
# gruesse_name("Oliver")
#
#
# #Methode mit Rückgaebwert
# def addieren(a, b):
#     return a + b
#
# addieren(1,2)
#
# auffangen = addieren(1,2)
# print(auffangen)
#
# print(addieren(3,4))
#
# print(addieren(10,12))
# print(addieren(8,14))
# print(addieren(33,66))


#funktion mit default Parameter
def vollstaendiger_name(vorname, nachname = "Schmitt"):
    print(f"Hallo {vorname} {nachname}")

vollstaendiger_name( vorname= "Andreas", nachname= "Burry")
