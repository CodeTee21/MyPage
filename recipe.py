# print("Succesfully printed!")
# import keyword

# # Check if a word is a keyword
# print(keyword.iskeyword("if"))      # True
# print(keyword.iskeyword("hello"))   # False
# print(keyword.iskeyword("for"))     # True
# print(keyword.iskeyword("my_var"))  # False

# def calculate_shipping(total):
#     # Free shipping for orders over ₦50
#     if total > 50:
#         return 0
#     # Standard shipping for smaller orders
#     else:
#         return 5.99
# print(calculate_shipping(90))


# {
#     "id": 42,
#     "quote": "First, solve the problem. Then, write the code.",
#     "author": "John Johnson"
# }

# import requests

# response = requests.get("https://dummyjson.com/quotes/random")
# print(f"status_code: {response.status_code}")
# data = response.json()

# quote = data["quote"]
# author = data["author"]
# print(f'\n"{quote}" - {author}')
