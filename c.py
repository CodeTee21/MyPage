# def safe_calculator(a, operator, b):
#    match operator:
#     case "+":
#         return a + b
#     case "-":
#         return a - b
#     case "*":
#         return a * b
#     case "**":
#         return a ** b
#     case "/":
#         if b == 0:
#             return "Cannot divide by zero"
#         return round((a/b), 2)
#     case "%":
#         if b == 0:
#             return "Cannot divide by zero"
#         return b
#     case _:
#         return "Invalid operator"
    


    
# # value = "python"

# # # # (value[:0])
# # # print(value[-1])

# # # print(dir(value))

# # print()

# # def reverse_string(value):
# #     new_value = "".join(reversed(value))
# #     return new_value

# # print(reverse_string('hello'))

# # import sys

# # sys.argv[0] is always the script name itself!
# # sys.argv[1] is the first word typed after the script name.

# # if len(sys.argv) > 1:
# #     user_name = sys.argv[1]
# #     print(f"Hello, {user_name}!")
# # else:
# #     print("Error: You forgot to provide a name!")
# #     sys.exit(1)  #  Exit immediately with an error status!

# # import sys
# # try:
# #    print("My name is Ajibaye fathiat", sys.argv[1])
# # except ValueError:
# #    print("Checking your text and try again")

# # import sys
# # if len(sys.argv) < 2:
# #     print("Too few arguments")
# # elif len(sys.argv) > 2:
# #     print("Too many arguments")
# # else:
# #     print("Hello, my name is", sys.argv[1])

# # import sys

# # if len(sys.argv) < 2:
# #     sys.exit("Too few arguments")
# # for arg in sys.argv[:1]:
#     # print("hello, my name is", arg)

# # import cowsay
# # import sys

# # if len(sys.argv) == 2:
# #     cowsay.trex("hello, " + sys.argv[1])

# # import requests
# # import sys

# # if len(sys.argv) != 2:
# #     sys.exit()

# # response = requests.get("https://itunes.apple.com/search?entity=song&limit=term=" + sys.argv[1])
# # print(json.dumps(response.json(), indent=2))


# # fathiat Ajibaye Omotolani

# import requests

# response = requests.get("https://jsonplaceholder.typicode.com/users")

# users = response.json()

# print(users[0]["name"])

# import requests

# response = requests.get("http://jsonplaceholder.typicode.com/users?id=5&name=Chelsey Dietrich")
# data = response.json()
# print(data)
# print(data[3]["email"])
# for user in data:

# print(data)
# print(response.status_code)
# if response.status_code == 200:
#     print("Success")
# else:
#     print("Something went wrong")


# even_list = [8, 9, 0, 5, 6, 2, 4]
# for even in even_list:
#     if even%2 == 0:
#         print(f"{even}: even")
#     else:
#         print(f"{even}: odd")

fattty = [7,9,5,3,1,2,4]
fattty.sort()
print(fattty)