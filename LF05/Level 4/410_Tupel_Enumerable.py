# tupel kann nicht mehr verändert verden
# tupel kann nicht erweitert werden

mein_tupel = (1, 2, 3, 4, 5, "string", True)
print(type(mein_tupel))     # <class 'tuple'>
print(mein_tupel)           # (1, 2, 3, 4, 5, 'string', True)

# Länge des Tupels aufrufen
leange = len(mein_tupel)
print(leange)

# Zugriff auf ein einzelnes Element
element = mein_tupel[5]
print(element)              # string

# Achtung: Tupel sind unveränderlich! Deswegen können elemente darin nicht geändert werden
# mein_tupel[0] = "Hallo Welt!" # TypeError: 'tuple' object does not support item assignment

# Prüfen ob ein Element im Tupel enthalten ist
ist_enthalten = 42 in mein_tupel
print(ist_enthalten)        # False

# mein_tupel.clear()          # AttributeError: 'tuple' object has no attribute 'clear'
mein_tupel = None
print(mein_tupel)

# beim Verlassen der Methode wird der tupel wieder "gelöscht"
def TimetoLife():
    x = ()



