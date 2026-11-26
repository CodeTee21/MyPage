# def main():
#     phone = "674-495-1000"
#     print(phone[4:])

# main()

# def main():
#     WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}
#     print("Welcome to speling Bee!")
#     print("Yours letters are: A I P C R H G")

#     # while len("{len(WORDS)} words left!"):
#     while len(WORDS) > 0:
#         print(f"{len(WORDS)}words left!")
#         guess = input("Guess a word: ")

    # # TODO:
    # if guess == "GRAPHIC":
    #     WORDS.clear()
    #     print("You've Won!")
    #     if guess in WORDS.keys():
    #         points = WORDS.pop(guess)
    #         print(f"God job! You scored (points) points.")
    # print("That's the game!")
# main()

# def main():
#     name = input("Enter your name: ")
#     age = input("Enter your age? ")
#     print("Hello", name, "!")

# main()

# def fathiat():
#     has_torch = True
#     battery_level = 50

#     if has_torch == True:
#         if battery_level > 0:
#             print("your torch lights up the dark room!")
#         else:
#             print("Your torch battery is dead!")
#         else:
#             print("If has_torch is False")


# Outer Loop (Runs 2 times: Day 1, Day 2)
# def main():
#  for day in [1, 2]:
#     print(f"--- Day {day} ---")
    
#     # Inner Loop (Runs 3 times for EACH day)
#     for meal in ["Breakfast", "Lunch", "Dinner"]:
#         print(f"Eating {meal}")
# main()

# def main():
#     for x in [1, 2, 3]:
#      for y in ["A", "B"]:
#         print("Hello")
# main()

# def attendance():
#     for group in ["Class A", "Class B"]:
#       for students in ["Alice", "Bob"]:
#           print(f"Checking {group} in {students}")


# attendance()

# Outer loop: Handles the days
# def main():
#  for day in ["Day 1", "Day 2"]:
#     print(day)
    
#     # Inner loop: Handles the exercises for THAT day
#     for exercise in ["Pushups", "Situps"]:
#         print(f"  - {exercise}")
#     for squats in ["Down"]:
#        print(f"   -{squats}")
# main()

# def main():
    # for category in ["Fruits", "Vegetables"]:
        # print(f"___Category: {category} ---")

        # for item in ["Apple", "Stop", "Banana"]:
        #     if item == "Stop":
#                 print(" Hit Stop! Exiting innr loop.")
#                 break

#             print(f" Item: {item}")
#             # break
  
# main()

# def find_five():
#     for i in [1, 2, 3, 4, 5, 6, 7, 8]:
#         print(f"Checking number {i}")
#         if i == 5:
#             print("Found 5!")
#             break
# find_five()

# def main():
#     gates = ["Gate 1","Gate 2"]
#     for gate in gates:
#         print(f"\n--- Opening {gate} ---")
#         people_in_line = ["Alice", "", "Fathiat", "Intruder", "Bob"]

#         for person in people_in_line:
#             if person == "":
#                 print(" [Sensor Glitch] Empty reading... skipping.")
#                 continue

#             if person == "Intruder":
#                     print(" [Security Alert] Banned individual detected! LOCKING DOWN GATE!")
#                     break
#             print(f" [Access Granted] Welcome inside, {person}!")
# main()

# def main():
#  person = "VIP_Guest"

#  if person == "VIP_Guest":
#     pass  # <--- Tells Python: "I know code goes here, ignore it for now!"

#  print("System checked.")
# main()

# def main():
#     for i in range(1, 4):
#         for j in range(1, 4):
#             print(f"i={i}, j={j}")
# main()
# def greet(name):
#     """This function greets the user."""
#     print(f"Hello, {name}!")
# greet("QA Insights")

# def calculator_tax(price):
#     total = price * 1.10
#     return total
# # final_price = total
# # print(final_price)
    
# final_price = calculator_tax(100)
# print(final_price)

# from helper import get_words, save_counts

# def main():
#     words = get_words("address.txt")
#     lowercase_words = [word.lower() for word in words if len(word)]

#     counts = {word: words.count(word) for word in lowercase_words}

#     save_counts(counts)

# main()

# def main():
#     history = []
#     while True:
#         action = input("Action: ")
#         if action == "Undo":
#             undone = history.pop()
#             print(f"Undone: {undone}")
#             # history.pop()
#         elif action == "Restart":
#            history.clear()
#         else:
#          history.append(action)
#         print(history)

# main()

# SHOWS = [
#     "Avatar: the last airbender",
#     "Ben 10",
#     " Sponge Square",
#     " farming is good!"
#     "Phineas and ferb",
#     "Kim possible"
# ]
# def main():
#     cleaned_shows = []
#     for show in SHOWS:
#         cleaned_shows.append(show.strip().title())
#     # print(cleaned_shows)
#     print(' '.join(cleaned_shows))

# main()

# from soil import Sample

# def main():
#     moisture = Sample()
#     print(f"Moisture is {moisture}%")
# main()
# def bubble_sort(list):
#     unsorted_until_index = len(list) - 1
#     sorted = False

#     while not sorted:
#      sorted = True
#     for i in range(unsorted_until_index):
#         if list[i] > list[i+1]:
#             sorted = False
#             list[i], list[i+1] = list[i+1], list[i]
#             unsorted_until_index = unsorted_until_index - 1
# list = [65, 55, 45, 35, 25, 15, 10]
# bubble_sort(list)
# print(list)

# def bubble(arr):
#     for neat in range(len(arr)):
#         for net in range(len(arr)-1):
#             if arr[net] > arr[net+1]:
#                 arr[net], arr[net+1] = arr[net+1], arr[net]
#     print(arr)
# bubble([3, 5, 1, 4, 7])

# def bubble(arr):
#     for i in range(len(arr)):
#         for j in range(len(arr)-1):
#             if arr[j] < arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
#                 print(arr)

# bubble([9,5,7,4,1])


# def solution(name, a, b, c):
#     sum = a+b+c
#     average = round(sum/3, 2)
#     maximum = max(a,b,c)
# #     return f"Student: {name}\nSum: {sum}\nAverage: {average}\nMaximum: {maximum}"
# try:
# # def number():
#     x = int(input("What is x? "))
#     # print(f"x is {x}")
# except ValueError:
#     print("x is not an integer")
# else:
#  print(f"x is {x}")

# try:
#     # 1. Put the "risky" code in here
#     age = int(input("Enter your age: "))
#     print(f"You are {age} years old!")

# except:
#     # 2. Put your backup plan in here
#     print("Oops! You must type a number, not text!")

# try:
#     number = int(input("What is the number that can divide 100? "))
#     ans = 100 / number
#     print(f"The answer is {ans}")
# except:
#     print("Cannot divide by Zero!") 
# fruits = ["apple", "banna", "cherry"]
# try:
#     pos = int(input("What's the position of items you want? "))
#     # types = ["apple", "banna", "cherry"]
#     print(f"Item Picked: {fruits[pos]}")
# except IndexError:
#     print("That item position doesn't exist in the list!")
# try:
#    age = int(input("HOw old are you? "))
#    print(f"I'm {age} years old")
# except ValueError:
#    print("You're ask for a whole number like '3, 4'.")
# try:
#    age = int(input("How Old are you? "))
#    print(f"Next Year you will be {age + 1}!")
# except ValueError:
#    print("Please enter your age in numbers not words!")
# phonebook = {
#     "Alice": "555-1234",
#     "Bob": "555-5678"
# }
# try:
#     name = input("The name you're looking for ")
#     print(f"The name was found in the {phonebook[name]}")
# except KeyError:
#     print("That contact was not found in your phonebook")
# try:
#     price = float(input("Enter item price: $"))
# except ValueError:
#     print("Invalid price! Please use numbers.")
# else:
#     discount = price * 0.90
#     print(f"Your discounted price for {price} is {discount}")
# finally:
#     print("Thanks for banking with us.")

# try:
#     number = int(input("Divide 50 by: "))
#     result = 50 / number
# except ZeroDivisionError:
#     print("You cannot divide 50 by Zero!")
# except ValueError:
#     print("You should type a whole number")
# else:
#     print(f"Success! 50 divided by {number} is {result}")
# finally:
#     print("Calculation attempt completed")




# name = input("enter ur name: ")


# user_name = "fathia"

# if name != user_name:
#     print("suffi")
# else:
#     print("correct")

# banana_order = "2"

# banana_count = int(banana_order)
# print(type(banana_count))

# user_input = "2"

# print(user_input.isdigit())


# def enter(age):
#     if age < 18:
#         return

#     print("You can enter")
# enter(16)

# x = 0

# while x < 5:
#     x = x + 1
#     print(x)

# temperature = 60

# while temperature < 100:
#     temperature += 10

#     if temperature > 70:
#         break

#     print(temperature)
# name = "  alice  "
# name =name.strip()

# print(name)

# price = 4.0

# print(f"Price: ₦{price:.2f}")

# sentence = "latte and espresso"

# words = sentence.join(" ")

# print(words)

# order = "espresso with milk and caramel and chocolate"

# result = order.split(" with ",1, " and ")

# print(result)

# Task 1:
# name = input("Age: ")
# name = int(name)
# name += 5
# print(name)

# Task 2:
# score = int(input("Your Score: "))
# if score >= 70:
#     print("Excellent")
# elif score >= 50:
#     print("Pass")
# else:
#     print("Fail")

# Task 3:
# for i in range(5):
#     print(f"number {i}")

# Task 4:
# number = 0
# while number < 6:
#     number += 1
#     print(number)

# Task 5:
# name = " fAtHiAt "
# name = name.strip().capitalize()
# print(name)

# Task 6:
# word = "Python"
# print(word[0:3])

# Task 7:
# name = "Fathiat"
# age = 15
# print(f"My name is {name} and I am {age} years old.")

# Task 8:
# sentence = "I love Python"
# sentence = sentence.split()
# print(sentence)

# # Task 9:
# name = input("Your name? ")
# age = int(input("Your Age? "))
# lang = input("Your fav lang? ")

# name = name.strip()
# if age >= 18:
#     status = "an adult"
# else:
#     status = "a minor"
# print(f"I am {age} years old, and I like {lang}. I am {status}.")
# AGE CHECKER
# try:
#     score = int(input("Your score: "))
#     if score > 100:
#         print("Invalid Character")
#     elif score >= 80:
#         print("Grade A")
#     elif score >= 60:
#         print("Grade B")
#     elif score >= 40:
#         print("Grade C")
#     elif score >= 20:
#         print("Grade D")
#     else:
#         print("Fail")
# AGE CHECKER
# except ValueError:
#     # print("Invalid input, try a number")
#     pass
try:
    user_age = int(input("Your Age: "))
    if user_age <= 0 or user_age >= 150:
        print("Enter a real Age")
    elif user_age >= 20:
        print("Adult")
    elif user_age >= 13:
        print("Teenager")
    else:
        print("Child")
except ValueError:
    print("type a number")

# Simple Login System
# username = input("L2E Username ").strip().lower()
# password = input("Password ").strip()
# if username == "fajibaye" and password == "Tolani":
#     print("Welcome!")
# else:
#     print("Wrong username or password")

# Number guessing game
# secret = "fatty"
# while True:
#     guess = input("Guess: ").lower()
#     if guess == secret:
#       print("You are right")
#       break
#     else:
#        print("Wrong! Try again")

# multiplication Table Generator
# generat = int(input("Enter number: "))
# for i in range(1, 13):
#     output = generat * i
#     print(f"{generat} * {i} = {output}")

# Word Counter
# sentence = input("What did you want to enter? ").split()
# print(len(sentence))

# Name Formatter
# name = input("Your name? ").strip().title()
# print(name)

# # Mini ATM
# balance = 15000
# while True:
#     print("1. Check Balance")
#     print("2. Deposit")
#     print("3. Withdraw")
#     print("4. Exit")
#     choice = input("Choose an option ")
#     if choice == "1":
#         print(f"Your balance is #{balance}")
#     elif choice == "2":
#         deposit = int(input("How much do you want to deposit? "))
#         if deposit > 0:
#             balance += deposit
#             print(f"#{deposit} deposited sucessfully.")
#         else:
#             print("Enter a valid amount.")
#     elif choice == "3":
#         withdraw = int(input("How much do you want to withdraw? "))
#         if withdraw <= 0:
#             print("Enter a valid amount.")
#         elif withdraw <= balance:
#             balance -= withdraw
#             print(f"#{withdraw} withdrawn successfully.")
#         else:
#             print("Insufficient Balance")
#     elif choice == "4":
#         print("Thank You for using our ATM.")
#         break
#     else:
#         print("Invalid option, Try Again.")

# Restaurant Bill Calculator
# food = int(input("How Much Food did you want to buy? "))
# tp = float(input("What percentage are you dropping? "))
# tip = tp / 100
# tip = food * tip
# total = food + tip
# print(f"The food price is {food}, the tip is {tip} and total bill is {total}")

# Quiz Game
score = 0
# for i in range(3):
# ques = int(input("What's 2+2? "))
# if ques == 4:
#     score += 1
#     print("Correct!")
# else:
#     print("Wrong!")
# state = input("What's the capital of Nigeria? ").lower()
# if state == "abuja":
#     score += 1
#     print("Correct!")
# else:
#       print("Wrong!")
# week = int(input("How many days are in a week? "))
# if week == 7:
#     score += 1
#     print("Correct!")
# else:
#       print("Wrong!")
# print(f"Score: {score}/3")
  
# Library Management System
# books = [
#     "python basics",
#     "go programming",
#     "harry potter",
#     "she is the pretty lady",
#     "things Fall apart"
# ]
# borrowed_books = []
# print("\n======== LIBRARY ========")
# print("1. View books")
# print("2. Borrow book")
# print("3. Return Book ")
# print("4. Exit\n")
# while True:
#   try:
#     student = int(input("How can i help you?\n "))
#     # for i in books:
#     if student == 1:
#        print("\nAvailables Books are:\n ")
#        if len(books) == 0:
#           print("No books available.")
#        else:
#         for book in books:
#          print(book)
#          print()
#     elif student == 2:       
#       ask = input("Enter the book name ").strip().lower()
#       if ask in books:
#         books.remove(ask)
#         borrowed_books.append(ask)
#         print(f"'{ask}' borrowed successfully.")
#       else:
#         print("Book not found or already borrowed.")
#     elif student == 3:
#        putdown = input("Enter the book name you want to return ").lower()

#        if putdown in borrowed_books:
#          borrowed_books.remove(putdown)
#          books.append(putdown)useful
#          print(f"'{putdown}' returned Successfully.")
#        else:
#           print("Wrong Book returned, I give you 2 days to return it or you pay for it")
#     elif student == 4:
#       print("Thank you for using our Library.")
#       break

#     else:
#        print("Invalid Option, Please Choose 1, 2, 3 or 4")
#   except ValueError:
#    print("Please enter a valid number.")