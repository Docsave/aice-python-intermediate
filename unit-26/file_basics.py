#5 lines of my choice
with open("register.txt", "w") as file:
    file.write("Saviour Isidore\n")
    file.write("Emediong Uwa\n")
    file.write("Ita Ikpeme\n")
    file.write("Uduak Isonguyo\n")
    file.write("Ekponobong Peter\n")

with open("register.txt", "r") as file:
    lines = file.readlines()

    for number, line in enumerate(lines, 1):
        print(f"{number}. {line.strip()}")


