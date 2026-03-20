

class  Pizza:

    def __init__(self, belag, durchmesser):
        self.belag = belag
        self.durchmesser = durchmesser

    def info(self):
        print(f"ich bin eine Pizza mein Belag ist {self.belag} und mein durchmesser ist {self.durchmesser}")

pizza = Pizza("Salami", 5)
#print(pizza.belag)
#print(pizza.durchmesser)

#Attribute aufrufen:
#print(pizza.belag)
#print(pizza.durchmesser)

pizza2 = Pizza("Funghi", 10)
#print(pizza2.belag)
#print(pizza2.durchmesser)

# Funktionen aufrufen
pizza.info()
pizza2.info()