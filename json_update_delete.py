import json
#Load JSON file
with open("update.json","r") as file:
    data=json.load(file)
print("Before:",data)
#update values
data["name"]="siddhu naik"
data["profile"]["city"]="Hyderabad"

#Add new fields
data["role"]="Software Developer"
data["skills"].append("Git")

#Delete fields
del data["profile"]["experience"]#delete nested key
del data["id"] #delete top key

#save updated json back to file
with open("update.json","w") as file:
    json.dump(data,file,indent=4)
print("\nAfter:",data)