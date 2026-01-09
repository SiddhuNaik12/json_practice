import json
with open("nested.json","r") as file:
    data=json.load(file)
#company
print("Comapany:",data["company"])
#first employee name
print("first employee:",data["employees"][0]["name"])
print("email:",data["employees"][0]["contacts"]["email"])
#list all employee names
print("\n all employees:")
for emp in data["employees"]:
    print(emp["name"],":",emp["role"])