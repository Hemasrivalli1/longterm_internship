class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def printname(self):
        print(self.fname, self.lname)

x = Person("John", "Doe")
x.printname()

class student(Person):
    pass
X = student("Mike", "Olsen")
x.printname()

class student(Person):
    def __init__(self, fname, lname):
        person.__init__(self, fname, lname)

class Student(Person):
    def __init__(self, fname, lname):
        super().__init__ (fname, lname)

class Student(Person):
    def __init__(self, fname, lname):
        super().__init(fname, lname)
        self.graduationyear = 2019

class Student(Person):
    def __init__(self, fname,lname, year):
        super().__init__(fname, lname)
        self.graduationyear = year

x = Student("Mike", "Olsen", 2019)
print(x.fname)
print(x.lname)
print(x.graduationyear)

class Student(Person):
    def __init__(self, fname, lname, year):
        super(). __init__(fname, lname)
        self.graduation = year 

    def welcome(self):
        print("welcome", self.fname, self.lname, "to the class of", self.graduationyear)
X = Student("Mike", "Olsen", 2019)
print(x.fname)
print(x.lname)
print(x.graduationyear)
