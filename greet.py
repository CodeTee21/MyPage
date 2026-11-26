# def main():
#     height = int(input("Height: "))
#     pyramid(height)

# def pyramid(n):
#     for i in range(n):
#         # print(i, end=" ")
#         print("#" * (i + 1))

# if __name__ == "__main__":
#    main()


# x = 10
# y = 0

# breakpoint()  # ⏸️ Python freezes right here!

# result = x / y

# distances = {
#     "Voyager 1": "163",
#     "Voyager 2": "136",
#     "Pioneer 10": "80 AU",
#     "New Horizons": "58",
#     "Pioneer 11": "44 AU"
# }

# def main():
#     spacecraft = input("Enter a spacecraft: ")

#     try:
#         au = float(distances[spacecraft])
#     except KeyError:
#         print(f"{spacecraft} is not in dictionary")
#         return
#     except ValueError:
#         print(f"Can't convert '{distances[spacecraft]}' to a float")
#         return
#     m = convert(au)
#     print(f"{m} m away")

# def convert(m):
#     return m * 149597870700
# main()

# def main():
#     pace = get_pace(miles=26.2, minutes=180)
#     print(f"You need to run each mile in {round(pace, 2)} minutes.")

# def get_pace(miles, minutes):
#     return minutes / miles

# main()

# age = int(input("Enter your age: "))

# if age < 0:
#     # We trigger an error manually because a negative age is invalid!
#     raise ValueError("Age cannot be a negative number!")

# print(f"Your age is {age}")