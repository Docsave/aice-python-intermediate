def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age (1-120:) "))
            if 1 <= age <= 120:
                return age 
            else:
                print("Invalid age! Enter a value between(1-120)")
        except ValueError:
            print("Invalid input! please enter a valid number")

def get_valid_score():
    while True:
        try:
            score = float(input("Enter your score(0-100): "))
            if 0 <= score <= 100:
                return score
            else:
                print("Invalid score! Enter a value between 0 and 100")
        except ValueError:
            print("Invalid input! Enter a valid number")

if __name__ == "__main__":
    age = get_valid_age()
    score = get_valid_score()

    print("\nInput Accepted")
    print(f"Age: {age}")
    print(f"Score: {score}")
