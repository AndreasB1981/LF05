

mein_dictionary = {"name" : "Max", "alter": 30, "stadt": "Berlin", "beruf": "Azubi"}
print(type(mein_dictionary))
print(mein_dictionary)


# Länge des Dictionarys aufrufen
laenge = len(mein_dictionary)
print(laenge)

# Zugriff auf ein einzelnes Element
element = mein_dictionary["name"]
print(element)          # Max

# Einzelnen Wert ändern
mein_dictionary["alter"] = 42
print(mein_dictionary)

# Neues Key-Value-Paar eintragen
mein_dictionary["hobby"] = "fahrrad fahren"
print(mein_dictionary)

# Element aus Dictionary löschen
del mein_dictionary["hobby"]
print(mein_dictionary)

# Dictionary leeren
mein_dictionary.clear()
print(mein_dictionary)