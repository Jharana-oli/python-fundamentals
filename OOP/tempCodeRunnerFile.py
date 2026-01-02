class Herbivore:
    def eat_plants(self):
        print("Eating plants")
class Carnivore:
    def eat_meat(self):
        print("Eating meat")
class Omnivore(Herbivore, Carnivore):
    def eat_everything(self):
        print("Eating everything")
class Bear(Omnivore):
    def roar(self):
        print("Bear is roaring")
b = Bear()
b.eat_plants()
b.eat_meat()
b.eat_everything()
b.roar()
