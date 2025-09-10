class parrot:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def sing(self,song):
        return "{} sing {}".format(self.name,song)
obj=parrot("Ellie",10)
print(obj.sing("happy"))