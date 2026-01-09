import requests
import json
url="https://jsonplaceholder.typicode.com/users"
response=requests.get(url)
#convert API response to JSON(dict/list)
data=response.json()
#print whole json
print("full json:",data)
#print first user
print("\nFirst user name:",data[0]["name"])
#print all usernames
print("\n Usernames")
for user in data:
    print(user["username"])