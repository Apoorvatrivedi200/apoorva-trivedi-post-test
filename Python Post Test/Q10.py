import json
from urllib.request import urlopen

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = urlopen(url)
    data = json.load(response)

    for user in data:
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("Phone:", user["phone"])

    file = open("users.json", "w")
    json.dump(data, file, indent=4)
    file.close()

    print("Total Users:", len(data))

except Exception as e:
    print("Error:", e)