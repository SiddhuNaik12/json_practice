import requests
import json
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "My First JSON Post",
    "body": "Learning Python JSON + API",
    "userId": 101
}
response=requests.post(url,json=data)
print("status code:",response.status_code)
print("Response JSON:",response.json())