def main():
   difficulty = input("Difficult or Casual? ")
   player = input("Singleplayer or Multiplayer? ")
   if difficulty == "Difficult":
      if player == "Multiplayer":
         recommend("Poker")
      else:
         recommend("klondike")
   else:
     if player == "Multiplayer":
      recommend("Hearts")
     else:
      recommend("Clock")

def recommend(game):
   print("You might like", game)

main()