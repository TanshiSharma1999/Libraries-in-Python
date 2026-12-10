import requests
#URL-UNIVERSAL RESOURCE LOCATOR
url="https://jsonplaceholder.typicode.com/posts/1"
response=requests.get(url,timeout=10)
print(response.status_code)

data=response.json()
print(data["userId"])
print(response.json()["title"])