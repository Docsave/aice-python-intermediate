python_students = {"Daniel", "Camsy", "John", "Micheal", "Gideon"}

SQL_students = {"John", "Camsy", "Uduak", "Issac", "Vicky"}

student_union = python_students | SQL_students
#python_students.union(SQL_students)
print(f"Union(|): {sorted(student_union)}")

student_intersection = python_students & SQL_students
print(f"Intersection(&): {student_intersection}")

student_difference = python_students - SQL_students
print(f"Difference(-): {student_difference}")



