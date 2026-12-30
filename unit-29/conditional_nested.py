# list of scorez
scores = [85, 45, 90, 72, 43, 55]

# using conditional expression in a list comprehension
results = ["Pass" if score >= 50 else "Fail" for score in scores]

print("Score:", scores)
print("Result:", results)

# nested list
nested_list = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
# flatten nested list using nested comorehension
flatten_list = [item for sublist in nested_list for item in sublist]

print("Nested list:", nested_list)
print("Flatten list:", flatten_list)

