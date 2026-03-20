
# List
meineListe = [1,2,3,5,True,"Hallo Welt!"]
print(meineListe)

# einzelnes Element erhalten / Indexbasiert!
print(meineListe[0])

# Wert Überschreiben
meineListe[0] = "Hallo Universum"
print(meineListe)

# Element hinzufügen
meineListe.append(42)
print(meineListe)

# Element einfügen
meineListe.insert(3,42)
print(meineListe)

# Element löschen
del meineListe[2]
print(meineListe)

# Inhalte komplet löschen
# meineListe.clear()
# print(meineListe)

# Über eine List iterieren
for i in range(0,len(meineListe)):
    print(meineListe[i])

# Bonus: 2 Dimensionale List
two_dimensional_list = [
    [1, 2, 3, 4],
    [10, 20, 30, 40],
    [100, 200, 300, 400],
]

# einzelnes element
print(two_dimensional_list[0][0])
print(two_dimensional_list[2][2])
print(two_dimensional_list[1][1])
print(two_dimensional_list[1][3])
