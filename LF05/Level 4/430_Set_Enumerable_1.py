# Set

mein_set = {1, 2, 3, 4, 5, 5}
print(type(mein_set))
print(mein_set)


# Länge des Sets aufrufen
leange = len(mein_set)
print(leange)

# Element hinzufügen
mein_set.add(6)
print(mein_set)
mein_set.add(4)
print(mein_set)

# Prüfen ob ein Element im Set enthalten ist
ist_enthalten = 5 in mein_set
print(ist_enthalten)            # True

# Set leeren
mein_set.clear()
print(mein_set)