filename=input("Enter filename: ")
try:
    file=open(filename, "r")
    content=file.readlines()

    if len(content)==0:
        print("File is empty!")
    else:
        print("Total number of lines in file:", len(content))

    file.close()

except FileNotFoundError:
    print("File does not exist!")
finally:
    print("Operation complete!")