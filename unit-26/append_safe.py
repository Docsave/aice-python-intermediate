with open("register.txt", "a") as file:
    file.write("Emaido Kuyak\n")
    file.write("Kufre Abasi\n")
    file.write("Iyakmmo Etin\n")

with open("register.txt", "r") as file:
    lines = file.readlines()

    for number, line in enumerate(lines, 1):
        print(f"{number}. {line}")

print("--------------------")

import os

file_name = "register.txt"
if not os.path.exists(file_name):
    print("File does not exist")

else:
    print("File exist already")
