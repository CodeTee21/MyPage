# # # import requests

# # # url = "https://jsonplaceholder.typicode.com/user/990s"

# # # response = requests.get(url)
# # # print(response.status_code)
# # # print(response.text)
# # # # print(response.text)
# # # # print(user["name"])
# # # # data = response.json()
# # # # print(type(data))
# # # # print(data[1]['name'])
# # # # print(data[2]["email"])
# # # # for user in data:
# # # #     print(data[0])
# # # import requests

# # # url = "https://jsonplaceholder.typicode.com/users/999"

# # # response = requests.get(url)

# # # if response.status_code == 200:
# # #     print("Request Successful!")
# # # else:
# # #     print("Request Failed!")

# # # def fatty():
# # #     print("Ajibaye")
# # # print("tola")

# # # import requests

# # # url = "https://jsonplaceholder.typicode.com/users"

# # # params = {
# # #     "id": 5
# # #     # "name": "Chelsey Dietrich"
# # # }

# # # response = requests.get(url, params=params)

# # # data = response.json()

# # # print(data)

# # import requests

# # url = "https://jsonplaceholder.typicode.com/users/1"

# # try:
# #     response = requests.get(url, timeout=10)
# #     response.raise_for_status()

# #     data = response.json()

# #     print("Name:", data["name"])
# #     print("Email:", data["email"])

# # except requests.exceptions.RequestException as error:
# #     print("Something went wrong:", error)

# import requests

# url = "https://jsonplaceholder.typicode.com/posts"

# new_post = {
#     "title": "Learning Python",
#     "body": "I am learning how APIs work.",
#     "userId": 1
# }

# response = requests.post(url, json=new_post)
# # 
# print(response.status_code)
# print(response.json())

# import requests

# url = "https://jsonplaceholder.typicode.com/users/1"

# updated_data = {
#     "name": "David"
# }

# response = requests.patch(url, json=updated_data)

# print(response.status_code)
# print(response.json())

# import requests

# url = "https://jsonplaceholder.typicode.com/posts"

# params = {
#     "_page": 1,
#     "_limit": 10
#     }

# response = requests.get(url, params=params)

# data = response.json()

# print(data)

# import requests

# url = "https://jsonplaceholder.typicode.com/users"
# response = requests.get(url)
# if response.status_code == 200:
#     users = response.json()
#     for user in users:
#         print(user["id"], user["name"])
# else:
#     print("Failed to fetch users")

# import requests

# url = "https://jsonplaceholder.typicode.com/users"
# detail = int(input("Enter your ID: "))
# response = requests.get(detail)
# users = response.json()
# print(users)