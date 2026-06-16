import json
students = [
    {
        "name": "Aman",
        "age": 20,
        "city": "Delhi",
        "course": "CSE",
        "marks": 75
    },
    {
        "name": "Priya",
        "age": 21,
        "city": "Mumbai",
        "course": "AIML",
        "marks": 68
    },
    {
        "name": "Rahul",
        "age": 22,
        "city": "Pune",
        "course": "BSc",
        "marks": 82
    },
    {
        "name": "Sneha",
        "age": 20,
        "city": "Indore",
        "course": "B.Com",
        "marks": 90
    }
]

with open("students.json", "w") as f:
    json.dump(students, f, indent=4)
print("Data saved!")

with open("students.json", "r") as f:
    data = json.load(f)

print("\nStudents with marks greater than 70:")
for student in data:
    if student["marks"]>70:
        print(student)

print("\nTotal number of students:",len(data))