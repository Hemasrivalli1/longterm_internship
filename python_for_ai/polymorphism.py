class car:
    def __initi__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print("sail")
class boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print("fly")
car1 = car("Ford", "Mustang")
boat1 = boat("Ibiza", "Touring 20")
for x in (car1, boat1):
    x.move() 
