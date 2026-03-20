
class Pizza:

    def __init__(self, belag, durchmesser):
        self.belag_ = belag
        self.durchmesser_ = durchmesser

    def info(self):
        print(f"ich bin eine Pizza mein Belag ist {self.belag_} und mein Durchmesser ist {self.durchmesser_}")


pizza = Pizza("Salami", 5)
print(pizza)
print(type(pizza))

# Attribute aufrufen
print(pizza.belag_)
print(pizza.durchmesser_)

pizza2 = Pizza("Funghi", 10)
print(pizza2.belag_)
print(pizza2.durchmesser_)


# Funktionen Aufrufen
pizza.info()
pizza2.info()
