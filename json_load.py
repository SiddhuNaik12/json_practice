import json
with open("data.json","r") as file:
    data=json.load(file)
print(data)
print(type(data))
print("Company:",data["company"])
print("Employees:",data["employees"])
print("First location:",data["locations"][0])
