City=["Bhopal","Mumbai","Kolkata","Chennai","Pune","Gurgaon","Hydrabad","Gujrat"]

print(City[:4])

print(City[4:])

City.append("Goa")
print(City)

City.remove("Bhopal")
print(City)

t=tuple(City)
print(t)