
def start():
    benutzername = input("Bitte geben Sie Ihren Benutzernamen ein: ")
    print(f"user hat {benutzername} eingebeben")

    passwort = input("Bitte geben Sie Ihr Passwort ein: ")
    print(f"user hat {passwort} eingebeben")

    checkInputs(benutzername, passwort)

def checkInputs(benutzername, passwort):
    global errorcounter
    if benutzername == "aburry" and passwort== "1893":
        print("Login erfolgreich")
    else:
        errorcounter += 1
        print(f"errocounter = {errorcounter}")
        if errorcounter >= 3:
            print("Programm wird abgebrochen")
        elif errorcounter < 3:
            start()





errorcounter = 0

start()
