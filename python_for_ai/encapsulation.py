class person:
    def __init__(self, name, age):
        self.name = name
        self._age = age 

    def get_age(self):
        return self.__age
    def set_age(self):
        if age> 0:
        self.__age= age
        else:
           print("age must be positive")
        
p1= person("hema , 20")
print(p1.name)
print(p1.__age)

p1.set_age(21)
print(p1.get_age())
