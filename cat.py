# i = 3
# while i != 0:
#     print("I'm hungry")
#     i -= 1

# i = 0
# while i < 3:
    # print("I'm hungry")
    # i += 

# for i in range(3):
#     print("rice")

# print("meow\n" * 3, end="")

# n = int(input("What's n? "))
# if n < 0:
#     n = int(input("What's n? "))
#     if n < 0:
#         n = int(input())

# while True:
#     n = int(input("What's n? "))
#     if n > 0:
#         continue
#     else:
#         break

# while True:
#     n = int(input("What's n? "))
#     if n > 0:
#      break

# for _ in range(n):
#     print("meow")

# def main():
#     number = get_number()
#     meow(number)

# def get_number():
#    while True:
#       n = int(input("What's n? "))
#       if n > 0:
#          return n

# def meow(n):
#     for _ in range(n):
#      print("meow")

# main()
# def greet_customer(name):
#     print("Welcome to the coffe shop!")
#     print("Customer:", name)
# greet_customer("fatty")
# greet_customer("Tola")

# def calculate_total(price, quantity):
#     total = price * quantity
#     return total
# # print(total)
# total = calculate_total(3, 5)
# print(total)

# def coffee_order(name,drink,size):
#     print("Customer:",name)
#     print("Drink:", drink)
#     print("Size:", size)
# coffee_order("Alice","Latte","Large")
# coffee_order(name = "Alice", drink= "Latte", size= "Large")

# def pizza_order(customer, pizza, size="Medium"):
#     print("Customer:", customer)
#     print("Pizza:", pizza)
#     print("Size:", size)
# pizza_order("John","Pepperoni")
# pizza_order("John","Pepperoni","Large")
# sales = 0

# def order():
#     local = 0

#     global sales

#     local += 1
#     sales += 1

#     print(local, sales)

# order()
# order()


def parent():
    message = "Hello"

    def child():
        nonlocal message
        message = "Hi"

    child()
    print(message)

parent()