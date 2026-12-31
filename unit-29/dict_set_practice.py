# two parallel list
names = ["Micheal", "Gabriel", "Raphar", "Alpha", "Omega"]
scores = [85, 50, 62, 90, 88]

# dictionary comprehension using zip()
student_scores = {
        name: score for name, score in zip(names, scores)
}
print("\nStudent Scores:")
print(student_scores)

# list containing duplicate names
students = ["John", "James", "Mary", "Micheal", "David", "Daniel"]

# setting comorehension to extract unique firdt letters
unique_letters = {name[0] for name in students}

print("\nUnique First Letters:")
print(unique_letters)
