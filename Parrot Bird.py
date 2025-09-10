class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
obj=parrot("Ellie",10)
print("Ellie is a",obj.species)
print("My bird's name is",obj.name)
print("My bird's age is",obj.age)