# import requests

# url = "https://jsonplaceholder.typicode.com/posts"

# params = {
#     "userId": 2
# }

# response = requests.get(url, params=params)

# if response.status_code == 200:
#     data = response.json()
#     for post in data:
#         print(post["id"], post["title"])
#     # print(data)
# else:
#     print("Something went wrong!")


# import requests

# url = "https://jsonplaceholder.typicode.com/posts"

# params = {
#     "userId": 3,
#     "_page": 2,
#     "_limit": 5
# }

# response = requests.get(url, params=params)
# data = response.json()
# for post in data:
#     print(post["id"], post["title"])

# import requests

# url = "https://jsonplaceholder.typicode.com/posts"

# data = {
#     "title": "Learning Python APIs",
#     "body": "I am learning how to send data.",
#     "userId": 1
# }
# response = requests.post(url, json=data)

# print(response.status_code)
# print(response.json())

# import requests

# url = "https://jsonplaceholder.typicode.com/posts/1"

# data = {
#     "title": "Learning Python APIs"
# }
# response = requests.patch(url, json=data)

# print(response.status_code)
# print(response.json())

# import requests

# url = "https://jsonplaceholder.typicode.com/posts/1"

# response = requests.delete(url)

# # print(response.status_code)
# print(response)

# import requests

# url = "https://jsonplaceholder.typicode.com/users"

# userId = input("Enter your Id: ")
# params = {
#     "id": userId
# }
# response = requests.get(url,params=params)
# data = response.json()
# if data:
#     print(data[0]["name"],data[0]["email"],data[0]["address"]["city"])
# else:
#     print("NOt found")


# USER INFORMATION FINDER
# Part 1: Request user Information
import requests

url = "https://jsonplaceholder.typicode.com/users"
try:

    userId = input("Enter your ID: ")

    params = {
        "id": userId
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    if data:
        print("Name:", data[0]["name"])
        print("Email:", data[0]["email"])
        print("City:", data[0]["address"]["city"])
    else:
        print("User Not Found")
except requests.exceptions.RequestException as error:
    print("Error:", error)