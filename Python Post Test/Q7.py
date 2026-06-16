#set
student={"Rahul","Apoorva","Yash","Priya","Arpita","Yash"}
print(student)

student.add("Neha")
student.add("John")
print(student)

#Dictionary
marks={
    "Rahul":85,
    "Priya":90,
    "Rohan":78,
    "Neha":55
}
for name, marks in marks.items():
    if marks>=75:
        print(f"{name} Distinction:{marks}")
    elif marks>=60:
        print(f"{name} Pass with:{marks}")
    else:
        print(f"{name} Fail:{marks}")