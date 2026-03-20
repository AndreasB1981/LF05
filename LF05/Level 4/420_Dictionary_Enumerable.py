

mein_dictionary = {"name" : "Max", "alter" : 30,"stadt" : "Berlin", "beruf" : "Fachinformatiker"}
print(type(mein_dictionary))
print(mein_dictionary)



#länge des Dictionarys aufrufen:
laenge = len(mein_dictionary)
print(laenge)

#Zugriff auf ein einzelnes Element
element = mein_dictionary["stadt"]           # Berlin
print(element)

#Einzelner WErt ändern
mein_dictionary["stadt"] = "München"
print(mein_dictionary)        # {'name': 'Max', 'alter': 30, 'stadt': 'München', 'beruf': 'Fachinformatiker'}


#Neues Key-Value-Paar eintragen
mein_dictionary["hobby"] = "fahrrad fahren"  # {'name': 'Max', 'alter': 30, 'stadt': 'München', 'beruf': 'Fachinformatiker', 'hobby': 'fahrrad fahren'}
print(mein_dictionary)

#Element aus Dictionary löschen
del mein_dictionary["hobby"]
print(mein_dictionary)           #{'name': 'Max', 'alter': 30, 'stadt': 'München', 'beruf': 'Fachinformatiker'}


#Dictionary leeren
mein_dictionary.clear()
print(mein_dictionary)         # {}





