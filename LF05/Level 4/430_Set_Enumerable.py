
#Set

mein_set = {1, 2, 3, 4, 5, 5}
print(type(mein_set))   # <class 'set'>
print(mein_set)      # {1, 2, 3, 4, 5}    ; Set gibr nie die gleichen Werte mehrmals aus...


# länge des Sets
laenge = len(mein_set)
print(laenge)       # 5


#element = mein_set[0]    # TypeError: 'set' object is not subscriptable

mein_set.add(6)
print(mein_set)     #{1, 2, 3, 4, 5, 6}

mein_set.add(4)
print(mein_set)     #{1, 2, 3, 4, 5, 6}   ; 4 wird nicht zusätzlich ausgegeben, da schon vorhanden


mein_set.remove(6)
print(mein_set)

#prüfen ob eine Element im Set enthalten ist
ist_enthalten = 5 in mein_set
print(ist_enthalten)    # True

#Set leeren
mein_set.clear()
print(mein_set)



