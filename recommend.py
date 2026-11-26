# def main():
#  difficulty = input("Difficult or Casual? ")
#  players = input("Single-Player or Multiple-Player? ")

#  if difficulty == "Difficult":
#   if players == "Multiple-Player":
#    recommend ("Poker")
#   elif players == "Single-Player":
#    recommend("Klondike")
#   else:
#    print("Enter a valid number of player ")
#  elif difficulty == "Casual":
#   if players == "Multiple-Player":
#    recommend("Heart")
#   elif players == "Single-Player":
#    recommend("clock")
#   else:
#    print("Enter a valid number of player ")
#  else:
#   print("Enter a valid Difficulty ")
   
# def recommend(game):
#     print("You might like", game)
# main()


def main():
    difficulty = input("difficult or casual? ")
    # player = input("multiplayer or singleplayer? ")
    if not difficulty == "difficult" or difficulty == "casual":
        print("enter a valid difficulty")
        return
    
    player = input("multiplayer or singleplayer? ")
    if not player == "multiplayer" or player == "singleplayer":
        print("enter a valid number of player")
        return
    if difficulty == "difficult" and player == "multiplayer":
        recommend("Poker")
    elif difficulty == "difficult" and player == "singleplayer":
         recommend("Klondike")
    elif difficulty == "casual" and player == "multiplayer":
             recommend("hearts")
    else:
        recommend("Clock")

def recommend(game):
    print("I might like", game)

main()
