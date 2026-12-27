def safe_file_loader(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error:'{filename}' does not exist.")
    else:
        print(f"Succesfully read '{filename}'")
        print("File content:")
        print(content)

safe_file_loader("safe_loader_file.py")
print("------------------")

safe_file_loader("missing_file.txt")
