with open("input.txt", "w") as file:
    file.write("Python")
    file.write("Javascript")
    file.write("HTML")
    file.write("CSS")
    file.write("c++")


with open("input.txt", "r") as file:
    lines = file.readlines()

    cleaned_lines = []

    for line in lines:
        cleaned_line = line.strip()
        if cleaned_line:
            cleaned_lines.append(cleaned_line)

    with open("report.txt", "w") as file:
        file.write("PROGRAMMING LANGUAGES\n")

        file.write("==========================\n\n")
        for number, language in enumerate(cleaned_lines, 1):
            file.write(f"{number}. {language}\n")

            file.write(f"\nTotal Languages: {len(cleaned_lines)}")

            print("Report Generated!")




