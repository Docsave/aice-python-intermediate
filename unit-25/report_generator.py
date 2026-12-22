import my_utils
import datetime

def generate_report():
    print("-" *40)
    print("              TODAY'S REPORT")
    print("-" *40)

    today = datetime.date.today()

    print(f"Date: {today}")
    print(f"Message: {my_utils.greet('Python Learner')}")

    print("-" *40)
    print("      Report generated successfully")
    print("-" *40)

if __name__ == "__main__":
    generate_report()

