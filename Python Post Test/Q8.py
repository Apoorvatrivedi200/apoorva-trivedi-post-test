import os
file=open("employees.txt", "w")
file.write("Rahul - 30000\n")
file.write("Priya - 35000\n")
file.write("Amit - 40000\n")
file.write("Neha - 45000\n")
file.write("Rohan - 50000\n")
file.close()

file = open("employees.txt", "r")
print(file.read())
file.close()

file = open("employees.txt", "a")
file.write("Karan - 55000\n")
file.write("Sneha - 60000\n")
file.close()

print("Updated Employee Records:")
file = open("employees.txt", "r")
print(file.read())
file.close()

if os.path.exists("employees.txt"):
    print("employees.txt exists.")
else:
    print("employees.txt does not exist.")

os.remove("employees.txt")
print("employees.txt has been deleted.")

