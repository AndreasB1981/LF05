# Globale Variablen sind außerhalb von Funktionen definiert und können im gesamten Programm verwendet werden.
globale_variable = "Ich bin global"
#
# def beispiel_funktion():
#     # Lokale Variable, nur innerhalb dieser Funktion gültig.
#     lokale_variable = "Ich bin lokal"
#     print(lokale_variable)  # Gibt die lokale Variable aus.
#     print(globale_variable)  # Zugriff auf die globale Variable ist auch möglich.
#
# beispiel_funktion()
# Zugriff auf die lokale Variable außerhalb ihrer Funktion führt zu einem Fehler.
# print(lokale_variable)  # Fehler: lokale_variable ist nicht definiert.

# def schatten_funktion():
#     globale_variable = "Lokal überschrieben"
#     print(globale_variable)
#
# schatten_funktion()
# print(globale_variable)

def nichtMehrSchatten_funktion():
    global globale_variable
    globale_variable = "Lokal überschrieben"
    print(globale_variable)


nichtMehrSchatten_funktion()
print(globale_variable)