# def main():
#     color = input("What is the traffic light color, is it 'red', 'yellow', or 'green'? ")
#     if color == "red":
#         print("Stop!")
#     elif color == "yellow":
#         print("Slow down!")
#     elif color == "green":
#         print("Go!")
#     else:
#         print("Invalid color!")

# main()

# def main():
#     height = int(input("How tall are you in inches? "))
#     if height >= 48 and height <= 80:
#         print("You can ride the roller coaster!")
#     else:
#         print("Sorry, you do not fit the safety limits.")
# main()
# def main():
#     day = input("What day of the week is today? ")
#     if day == "Saturday" or day == "Sunday" or day == "Monday":
#         print("Enjoy the weekend discount")
#     else:
#         print("Regular weekday prices apply")
# main()

# def main():
#     ticket = int(input("What is your ticket number? "))
#     # ticket = 8
#     if ticket % 2 == 0:
#         print("Please go to Line A.")
#     else:
#         print("Please go to line B")
# main()

# def main():
#     simple = input("What is your Favourite video game console? ")
#     match simple:
#         case "PlayStation" | "Xbox":
#          print("That's a home console!")
#         case "Switch":
#          print("That's a Hybrid Console!")
#         case _:
#           print("Unknown console!")
# main()

# def main():
#     food = input("What are you eating for breakfast? ")
#     match food:
#         case "pizza" | "ice cream":
#             print("You are a rebel who makes their own rules!")
#         case "cereal" | "toast":
#              print("Ah, a classic and safe choice.")
#         case _:
#             print("An exotic choice! Enjoy your day.")
# main()

# def main():
#     i = 0
#     while i > 4:
#         print(i)
#         i = i + 1
# main()

# def main():
#     i = 3
#     while i > 0:
#         print(i)
#         i = i - 1
# main()

# def main():
#     i = 2
#     while i <= 6:
#         print(i)
#         i = i + 2
# main()

# def main():
#     for i in range(2, 4, 2):
#         print(i)
# main()

# def main():
#     playlist = ["Song A", "Song B", "Song C"]
#     playlist.append("Song D")
#     playlist.remove("Song B")
#     for song in playlist:
#         print(song)
#     #  print(playlist)
#     # print(len(playlist))
# main()

# def main():
#     red = ("255", "0", "0")
#     # red.append("40")
#     red[0] = 100
#     print(red)
#     # print(red[0])
# main()

# def main():
#     message = "SuperMan"
#     print(message[0:5])
#     print(message[5:])
# main()

# def main():
#     students = [
#     {"name": "Alice", "scores": [85, 90, 78]},
#     {"name": "Bob", "scores": [55, 60, 40]},
#     {"name": "Charlie", "scores": [95, 100, 92]}
# ]
#     if students[name] == "Bob":
#         print(students(name[0:2]))
#     else score > 70:
    #    print([name], passed with an average of [Average])

def main():
    vault_inputs = ["code_1234", "junk_999", "code_5678", "pass_0000", "code_9999"]
    if vault_inputs == "code":
        print("Access granted ID")
    else:
        print("Access Denied")