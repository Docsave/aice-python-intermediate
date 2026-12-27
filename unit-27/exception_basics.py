def safe_divide(a,b):
    try:
        return a / b
    
    except ZeroDivisionError:
        return "Error: cannot divide by zero."

def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        return "Error: Invalid number"
    
def safe_list_access(my_list, index):
    try:
        return my_list[index]
    except IndexError:
        return "Error: list index is out of range"

print("===SAFE DIVIDE===")
print(safe_divide(10, 2))
print(safe_divide(10, 0))

print("\n===SAFE CONVERT===")
print(safe_convert("25"))
print(safe_convert("hello"))

print("\n===SAFE LIST ACCESS===")
numbers = [10, 20, 30]
print(safe_list_access(numbers, 1))
print(safe_list_access(numbers, 5))


