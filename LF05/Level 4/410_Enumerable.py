# tupel kann nicht mehr verlängert werden
# tupel kann nicht erweitert werden

mein_tupel = (1, 2, 3, 4, 5, "string", True)
print(type(mein_tupel))    # class 'tuple'
print(mein_tupel)          # (1, 2, 3, 4, 5, 'string', True)

# länge des Tupels aufrufen

laenge = len(mein_tupel)
print(laenge)              # 7

#Zugriff auf ein einzelnes Element
element = mein_tupel[5]
print(element)             # string

# Achtung: Tupel sind unveränderlich! Deswegen können elemente darin nicht geändert werden
#mein_tupel[0] = "Hallo Welt!"   # TypeError: 'tuple' object does not support item assignment

# Prüfen ob ein Element in Tupel enthalten ist
ist_enthalten = 42 in mein_tupel
print(ist_enthalten)      # False

#mein_tupel.clear()        # AttributeError: 'tuple' object has no attribute 'clear'
#Tupel kann nicht gelöscht werden, kann aber mit NONE überschrieben und somit unbrauchbar
#mein_tupel = None
#print(mein_tupel)

#beim Verlassen der Methode wird der Tupel wieder gelöscht