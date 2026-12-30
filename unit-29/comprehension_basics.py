numbers = [2, 4, 6, 8, 10, 12, 14, 16]

# transforming every number by squaring it

squared_numbers = [number ** 2 for number in numbers]

# filtered number greater than the threshold
threshold = 8

filtered_numbers =[number for number in numbers if number > threshold]

#printing both result
print("Original numbers:", numbers)
print("Squared numbers:", squared_numbers)
print("Numbers above threshold:", filtered_numbers)


