# suche ein Objekt aus deiner Umgebung und er zeuge eine Klasse daraus.
# Objekte dieser Klasse sollen über mindestens 2 Attribute und Mindestens eine Methode verfügen.
# Der Konstruktor der Klasse soll mindestens ein weiteres Argument neben "self" annehmen
# Beweise das alles funktioniert in dem du ein Objekt erzeugst;
# alle seine Attribute ausgibst und alle seine Methoden ausführst

import time #für dne sleeper damit es gut aussieht



class MakeupProdukt:
    def __init__(self, name, farbe, größe, preis):
        self.name = name   #attribut 1
        self.farbe = farbe  # attribut 2
        self.größe = größe  #attribut 3
        self.preis = preis # attribut 4

    def nutzen(self):  #ausgabe der attribute
        print(f"Du trägst {self.name} in der Farbe {self.farbe} mit mindestens {self.größe} auf.")

    def beschreibung(self): #ausgabe der attribute
        print(f"{self.name} ({self.farbe}) kostet {self.preis} €. ")


# objekte werden erzeugt
Rogue = MakeupProdukt ("Bäckchen wie Daniella", "Rot", "5 gramm",  "12")
Lippenstift = MakeupProdukt ("Sinnliche Lippen wie Claudia", "Braun", "2 gramm",  "6.99")
Wimperntusche = MakeupProdukt (name= "Wimpern wie Andreas", farbe= "Schwarz", größe= "3 gramm", preis= "25")
Gelaber = MakeupProdukt (name= "Sinnfreies Gelaber von Ajay", farbe= "Blau", größe= "112 gramm", preis= "99.99")
Vlado = MakeupProdukt (name= "Joghurt der Vlado Art", farbe= "Minzgrün", größe="10 milliliter", preis= "18.99")
Fatima = MakeupProdukt (name= "Französisch wie Fatima", farbe= "Königsblau", größe= "15 gramm", preis= "25")
Lisa = MakeupProdukt (name= "Verlier dich in den Augen von Lisa", farbe= "Rubinrot", größe= "5 gramm", preis= "19.99")
#ausgabe der Attribute

print("Name: " , Rogue.name)
print("Farbe: ", Rogue.farbe)
print("Größe: ", Rogue.größe)
print("Preis: ", Rogue.preis)

#Methoden nutzung
Rogue.nutzen()
Rogue.beschreibung()

print()
print()
time.sleep (3)

print("Name: " , Lippenstift.name)
print("Farbe: ", Lippenstift.farbe)
print("Größe: ", Lippenstift.größe)
print("Preis: ", Lippenstift.preis)

#Methoden nutzung
Lippenstift.nutzen()
Lippenstift.beschreibung()

print()
print()
time.sleep (3)

print("Name: " , Wimperntusche.name)
print("Farbe: ", Wimperntusche.farbe)
print("Größe: ", Wimperntusche.größe)
print("Preis: ", Wimperntusche.preis)

#Methoden nutzung
Wimperntusche.nutzen()
Wimperntusche.beschreibung()

print()
print()
time.sleep (3)

print("Name: " , Gelaber.name)
print("Farbe: ", Gelaber.farbe)
print("Größe: ", Gelaber.größe)
print("Preis: ", Gelaber.preis)

#Methoden nutzung
Gelaber.nutzen()
Gelaber.beschreibung()

print()
print()
time.sleep (3)

print("Name: " , Vlado.name)
print("Farbe: ", Vlado.farbe)
print("Größe: ", Vlado.größe)
print("Preis: ", Vlado.preis)

#Methoden nutzung
Vlado.nutzen()
Vlado.beschreibung()

print()
print()
time.sleep (3)

print("Name: " , Fatima.name)
print("Farbe: ", Fatima.farbe)
print("Größe: ", Fatima.größe)
print("Preis: ", Fatima.preis)

#Methoden nutzung
Fatima.nutzen()
Fatima.beschreibung()

print()
print()
time.sleep (3)

print("Name: " , Lisa.name)
print("Farbe: ", Lisa.farbe)
print("Größe: ", Lisa.größe)
print("Preis: ", Lisa.preis)

#Methoden nutzung
Lisa.nutzen()
Lisa.beschreibung()