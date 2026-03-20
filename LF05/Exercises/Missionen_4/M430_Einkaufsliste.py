#
# Schreibe ein Python-Programm, das folgende Schritte ausführt:
#
# Erstelle eine leere Liste namens einkaufsliste.
#
# Füge folgende Elemente zur Liste hinzu: "Milch", "Brot", "Eier".
#
# Gib die komplette Liste mit print() aus.
#
# Entferne das erste Element der Liste.
#
# Gib die Liste erneut aus, wobei jedes Element durchnummeriert dargestellt wird (z. B. 1. Brot).
#

# einkaufs_liste = ()
# print(einkaufs_liste)
#
# einkaufs_liste = {1: "Milch", 2: "Brot", 3: "Eier"}
# print(einkaufs_liste)
#
# del einkaufs_liste[1]
# print(einkaufs_liste)


einkaufs_liste = []
print(einkaufs_liste)

einkaufs_liste.extend(["Milch", "Brot", "Eier"])
print(einkaufs_liste)

einkaufs_liste.pop(0)
print(einkaufs_liste)

einkaufs_liste.extend(["Milch"])

for i, item in enumerate(einkaufs_liste):
    print(f"{i+1}, {item}")
