import json
json_str = '{"product": "Laptop", "price": 55000, "in_stock": true, "colors": ["black", "silver"]}'
data=json.loads(json_str)
print(data)
print(type(data))
print(data["product"],"\n",data["price"],"\n",data["colors"][0])