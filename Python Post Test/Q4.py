class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

class   StudentVerification:
    def set_age(self,age):
        if age<15 or age>30:
            print(InvalidAgeError("Invalid Age!"))
        else:
            print("Student Registered Successfully!")
    def set_marks(self,marks):
        if marks<0 or marks>100:
            print(InvalidMarksError("Invalid Marks!"))
        else:
            print("Student Registered Successfully!")
            
obj=StudentVerification()

try:
    age=int(input("Enter Age: "))
    marks=int(input("Enter Marks: "))
    obj.set_age(age)
    obj.set_marks(marks)
except InvalidAgeError as e:
    print(e)
except InvalidMarksError as e:
    print(e)
finally:
    print("completed!")
    

    