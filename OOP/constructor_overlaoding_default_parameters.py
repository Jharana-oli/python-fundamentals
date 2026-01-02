class Person:
    def __init__(self, name, age=None, address=None):
        self.name = name
        self.age = age
        self.address = address
p1 = Person("Jharana")
p2 = Person("Kyurisha", 22)
p3 = Person("Abantika", 23 ,"Kathmandu")
print(vars(p1))
print(vars(p2))
print(vars(p3))
