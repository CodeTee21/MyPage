# import random
# cards = ["rice", "beans", "yam", "semo", "egg", "bread"]
# def main():
#     print(random.choices(cards, k=3))

# main()

# import random
# cards = ["rice", "beans", "yam", "semo", "egg", "bread"]
# def main():
#     print(random.choices(cards, weights=[100, 0, 0], k=2))


# main()

# seed(0)

# import random

# select = random.randint(1,100)
# print(select)

# import random

# select = ["Ada", "John", "Mary","David"]
# choose = random.choices(select, k=2)
# print(choose)

# import random

# select = ["red", "blue", "green", "yellow"]
# random.shuffle(select)
# print(select)

# import random

# select = [10, 20, 30, 40, 50]

# set = random.sample(select, k=2)
# print(set)

# import random

# number = random.random()
# print(number)

# import ipaddress

# address = input("Enter an IP address: ")

# ip = ipaddress.ip_address(address)

# print("IP Version:", ip.version)

# import ipaddress
# ip = ipaddress.ip_address("192.168.1.10")
# # ip = ipaddress.ip_address("192.168.1.10")
# if ip.is_private == True:
#     print("This is a private IP")
# else:
#     print("This is not a private IP")
# print(ip.is_private)

# import ipaddress

# info = input("Enter your IP addresss: ")
# # ip = ipaddress.ip_address(info)
# try:
#     ip = ipaddress.ip_address(info)
#     # if ip == True:
#     print("Valid IP address")

# except ValueError:
    # print("Invalid IP address")

import socket
import ipaddress

website = input("Enter your website: ")
try:
    ip = socket.gethostbyname(website)
    addr = ipaddress.ip_address(ip)
    print("IP address:", addr)
    print("The address is valid.")
except socket.gaierror:
    print("Could not find the IP address. Check the website name or your connection.")
except ValueError:
    print("The address is not valid")
