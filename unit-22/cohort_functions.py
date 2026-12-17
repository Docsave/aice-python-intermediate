def get_grade(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 45:
        return "D"
    else:
        return "F"

def get_remark(grade):
    if grade == "A":
        return "Excellent"
    elif grade == "B":
        return "Good job"
    elif grade == "C":
        return "Good"
    elif grade == "D":
        return "Improve"
    else:
        return "Fail, try again"

def print_result(student):
    grade = get_grade(student["score"])
    remark = get_remark(grade)

    print(f"Name: {student['name']}")
    print(f"Score: {student['score']}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print("-------------------")

students = [
    {"name": "Johm", "score": 85},
    {"name": "Mary", "score": 72},
    {"name": "David", "score": 58},
    {"name": "Grace", "score": 42},
    {"name": "Peter", "score": 65}
]

for student in students:
    print_result(student)

