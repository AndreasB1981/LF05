# suche ein Objekt aus deiner Umgebung und er zeuge eine Klasse daraus.
# Objekte dieser Klasse sollen über mindestens 2 Attribute und Mindestens eine Methode verfügen.
# Der Konstruktor der Klasse soll mindestens ein weiteres Argument neben "self" annehmen
# Beweise das alles funktioniert in dem du ein Objekt erzeugst;
# alle seine Attribute ausgibst und alle seine Methoden ausführst

import time
class Auto:

    def __init__(self, Marke, Typ, Farbe, Preis):
        self.Marke = Marke
        self.Typ = Typ
        self.Farbe = Farbe
        self.Preis = Preis

    def info(self):
        print(f"Ich bin ein Auto der Marke {self.Marke} und mein Typ ist {self.Typ} in der Farbe {self.Farbe}")


    def preis(self):
        print(f"Der {self.Marke} {self.Typ} kostet {self.Preis}")

auto = Auto("VW", "Tiguan Allspace", "deepblue perleffect", 42999)
auto.info()
auto.preis()

time.sleep(3)
print()

auto2 = Auto("Audi", "A4", "titangrau metallic", 53999)
auto2.info()
auto2.preis()

