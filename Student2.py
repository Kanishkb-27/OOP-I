class student:
    grade=9
    name="Kanishk"
    def introduction(self):
        print("I am a student")
    def details(self):
        print("My name is",self.name)
        print("I study in grade",self.grade)
obj=student()
obj.introduction()
obj.details()