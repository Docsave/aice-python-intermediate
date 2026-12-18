def analyse(numbers):

    average = sum(numbers)  / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)

    return average, maximum, minimum

scores = [85, 73, 67, 90, 55, 38]

maximum, minimum, average = analyse(scores)
print(f"Maximum number is: {maximum}")
print(f"Minimum number is: {minimum}")
print(f"Average number is: {average}")

