import requests
import json

url = "http://localhost:5001"

headers = {
  'Content-Type': 'application/json'
}

data = {
    "name": "Eve",
    "age": 27,
    "role": "user",
    "department": "Marketing",
    "email": "eve@abc.com"
}
json.dumps(data)

#response = requests.request("GET", url, headers=headers)
Complete_url = url + "/addusers"
post_response = requests.request("POST", Complete_url, headers=headers, data=data)

#print(response.text)

print(post_response.text)