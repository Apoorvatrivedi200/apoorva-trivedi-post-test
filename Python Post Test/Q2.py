class Person :
    def walk(self):
        print("Walking!")
    def talk(self):
        print("Talking!")
        
class Teacher(Person):
    def teach(self):
        print("Teaching!")
    
class Student(Person):
    def study(self):
        print("Studying!")
        
t=Teacher()
t.walk()
t.talk()
t.teach()

s=Student()
s.walk()
s.talk()
s.study()
    