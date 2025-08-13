class Fruite:
    def __init__(self,name,color,flavor):
        self.name = name
        self.color = color
        self.flavor = flavor

    def favourates(self): # methods ( which are functions)
        self.fname = "apple" # attributes 
        self.fcolor = "red" # multiple attributes
        self.fflavor = "sweet"

    def details(self):
        print("my favourate ")
        print(f"name = {self.fname} \ncolor = {self.color} \nflavor = {self.flavor}")
        print("your favourate")
        print(f"name = {self.name} \ncolor = {self.color} \nflavor = {self.flavor}")


kunal = Fruite("banana","yellow","sweet") # constructor called
kunal.favourates() # accessing methods
kunal.details()

        