# Funktionen


print("Funktion ohne Rückgabewert")
def gruessen():
    print("Hallo Welt!")

print("Funktions-Aufruf: gruessen()")
gruessen()



print("Funktion mit Rückgabewert")
def summe(a, b):
    return a + b


ergebnis = summe(5, 3)
print("summe(5, 3)", summe(5, 3))
print("Funktions-Aufruf: ergebnis = summe(5, 3)", ergebnis)




print("Funktion mit named Parametern")
def vollstaendiger_name(vorname, nachname = "nix"):
    return vorname + " " + nachname

print(vollstaendiger_name("John", "Doe"))
print(vollstaendiger_name("John"))
print(vollstaendiger_name(nachname="John", vorname="Doe"))


