# Write a program that asks the user two questions:

# Spicy or Mild?
# Rice or Swallow?

# Based on the user's answers, recommend one of the following foods:

# Jollof Rice
# Fried Rice
# Egusi Soup
# Okra Soup

# def main():
#     type = input("Spicy or Mild? ")
#     food = input("Rice or Swallow? ")
#     if type == "Spicy":
#         if food == "Rice":
#             suggest("Jollof Rice")
#         else:
#             suggest("Okra Soup")
#     else:
#      if food == "Swallow":
#       suggest("Egusi Soup")
#      else:
#       suggest("Fried Rice")

# def suggest(meal):
#     print("I Feel Like Eating", meal)

# main()


def main():
    food = input("Spicy or Mild? ")
    meal = input("Swallow or Rice? ")
    if food == "Spicy":
        if meal == "Swallow":
            choose("Amala and Awedu")
        elif meal == "Rice":
            choose("Fried Rice and Egg")
        else:
            print("Enter a valid meal")
    elif food == "Mild":
        if meal == "Rice":
            choose("Jollof Rice and Beef")
        elif meal == "Swallow":
            choose("Eba and Egusi Soup")
        else :
            print("Enter a valid meal")
    else: 
        print("Enter a valid food")


def choose(dish):
    print("I will take", dish)

main()
