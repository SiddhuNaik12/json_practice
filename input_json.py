import json
# Taking JSON input from user
user_json = input("Enter JSON string: ")
# Convert JSON to Python dict
data = json.loads(user_json)
print("Converted Python Dict:", data)
# Print all keys and values
for key, value in data.items():
    print(key, ":", value)
