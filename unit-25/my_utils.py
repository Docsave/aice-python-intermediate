PASS_MARK = 50

def greet(name):
    print(f"Hello, {name}: Welcome to python.")

def calculate_average(score1, score2, score3):
    return (score1 + score2 + score3) / 3

def check_result(average):
    if average >= PASS_MARK:
        return "PASSED"
    else:
        return "FAILED"
