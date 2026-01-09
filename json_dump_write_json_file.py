import json
data={
    "name":"Siddhu",
    "age":23,
    "skills":["Python","Git","Data"],
    "active":True
}
with open("output.json","w") as file:
    json.dump(data,file,indent=4)