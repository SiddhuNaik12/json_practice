import json
student = {
    "id": 101,
    "name": "Ramesh",
    "marks": [85, 90, 92],
    "passed": True
}
json_nrml_text=json.dumps(student)
json_text=json.dumps(student, indent=4)
print(json_nrml_text)
print(json_text)
print(type(json_text))
print(type(json_nrml_text))
