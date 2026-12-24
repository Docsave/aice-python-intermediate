import csv


students = [
        {"name": "Saviour", "age": 33, "score": 97},
        {"name": "Akwaowo", "age": 28, "score": 78},
        {"name": "Ekemini", "age": 30, "score": 62},
        {"name": "Usoro", "age": 31, "score": 50},
        {"name": "Micheal", "age": 26, "score": 88}
]

with open("students.csv", "w", newline="") as file:
    fieldnames = ["name", "age", "score"]

    writer = csv.DictWriter(file, fieldnames = fieldnames)
    writer.writeheader()
    writer.writerows(students)

print("Records successfully written to CSV file")


with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(f"Name: {row['name']}, Age: {row['age']}, Score: {row['score']}")

