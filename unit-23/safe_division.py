def safe_divide(a, b):
    if b == 0:
        return None, "Error: cannot divide by zero"
    result = a / b
    return result, None

result, error = safe_divide(100, 4)

if error:
    print(error)
else:
    print(f"Valid division: 100 / 4 = {result}")

#invaid case
result, error = safe_divide(100, 4)
if error:
    print(f"Invalid division: {error}")
else:
    print(f"Result: {result}")





#print(safe_divide(100, 25))
#print(safe_divide(75, 0))

