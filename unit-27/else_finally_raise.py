def convert_to_number():
    try:
        user_input = input("Enter a number ")
        number = float(user_input)

    except ValueError:
        return "Error: please enter valid number"
    else:
        print(f"Converted successfully, your number is {number}")
    finally:
        print("Convertion process completed")

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print(f"Your age is {age}")

convert_to_number() # calling first functio

# call second function
try:
    check_age(-5)
except ValueError as error:
    print(f"Error: {error}")



