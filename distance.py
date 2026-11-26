# distances = {
#     "Voyager 1": 163,
#     "Voyager 2": 136,
#     "Pioneer 10": 80,
#     "New Horizons": 58,
#     "Pioneer 11": 44,
# }

# def main():
#     # for name in distances.keys():
#     #     print(f"{name} is {distances[name]} AU from Earth")
#       for distance in distances.values():
#            print(f"{distance} AU is {convert(distance)} m")

# def convert(au):
#     return au * 149597870700

# main()



# def main():
#     vault_inputs = ["code_1234", "junk_999", "code_5678", "pass_0000", "code_9999"]
#     for item in vault_inputs:
#         if item[0:4] == "code":
#          print("Access granted for ID: " + item[5:])
#         else:
#          print("Access Denied")
# main()
# def main():
#     vault_inputs = ["code_1234", "junk_999", "code_5678", "pass_0000", "code_9999"]
#     for item in vault_inputs:
#         if item[0:4] == "code":
#             print("Access granted for ID: " + item[5:])
#         else:
#             print("Access Denied")
# main()
# def main():
#    character = {
#       "name": "shade",
#       "health": "100",
#       "shield": "True",
#     #   "health": "80"
#    }
#    character["health"] = "80"
#    for i in character:
#     print(character)
# main()
# def main():
#   character = {
#     "health": "100",
#     "shield": "True"
#   }
#   print(character)
# main()
# def main():
#     character = {
#     "name": "Shade",
#     "health": 45,       # Note: Using integers/numbers now instead of strings!
#     "shield": "True",
#     "artifact": "Dragon Soul"
# }
#     if character["health"] > 45:
#         character["health"] = character["health"] - 20
#         character["artifact"] = "Dragon Soul"
#         # print("Item purchased successfully")
#         print("Item purchased successfully")
#     else:
#         print("Purchase denied! Health too low.")
# main()

# def main():
#     take_damage(200, 30)

# def take_damage(current_health,damage_amount):
#    new_health = current_health - damage_amount
#    print(f"Remaining health is {new_health}")
# main()

# def main():
#     score = 90
#     new_score = score + 10
#     print(new_score)
# main()
# def main():
#     final_score = add_bonus(120)
#     print(final_score)

# def add_bonus(score):
#     new_score = score + 20
#     return new_score
# main()
# def main():
#     character = {"name": "Shade", "health": 100}
#     character["health"] = take_damage(character["health"], 40)
#     print(character)
# # def take_damage(current_health, damage_amount):
# #     new_health = current_health - damage_amount
#     return new_health
# main()
# # def main():
# #     character = {"name": "Shade", "health": 100}
# #     character["health"] = take_damage(character["health"], 40)
# #     # take_damage(character["health"])
# #     print(character)

# # def take_damage(current_health, damage_amount):
# #     new_health = current_health - damage_amount
# #     return new_health

# # main()
# def main():
#   with open("combat_log.txt", "w") as file:
#       file.write("Character: Shade \n")
#       file.write("Status: Victorious")
#   print("Log file succesfully written!")
# main()

# def main():
#    with open("combat_log.txt", "r") as file:
#       content = file.read()
#       print(content)
# main()
# def main():
#   player = {
#     "name": "Shade",
#     "health": 100
#   }
#   boss = {
#     "name": "Dragon",
#     "health": 100
#   }
#   while player["health"] > 0 and boss["health"] > 0:
#     print("The battle rages on!")
#     break
# main()

# def main():
#     countdown = 5
#     while countdown > 0:
#         print(countdown)
#         countdown = countdown - 1
#     print("Blast off!")
# main()

# def main():
#     progress = 0
#     while progress < 100:
#         progress = progress + 20
#         print(f"Downloading... {progress}%")
#     print("Download Complete!")
# main()
# def main():
#     gold_bag = 0
#     while gold_bag < 100:
#         gold_bag = gold_bag + 5
#         print(f"Mined some gold! Total gold: {gold_bag}")
#     print("Bag is full! Heading back to Town")
# main()

def main():
    player = {
        "name": "dragon",
        "health": 100
    }
    boss = {
        "name": "Dragon",
        "health": 100
    }
    while player["health"] > 0 and boss["health"] > 0:
        # pass
        # if player["health"] > 0:
        #     print("")
        player["health"] = player["health"] - 25
        boss["health"] = boss['health'] - 20
        print(f"The Dragon attacks! Shade's health is now {player['health']}")
        print(f"Shade strikes back! The Dragon's health is now {boss['health']}")
    if player["health"] > 0:
            print("Shade has defeated the Dragon!")
    else:
           print("Shade has fallen in battle.... Game Over.")
main()












