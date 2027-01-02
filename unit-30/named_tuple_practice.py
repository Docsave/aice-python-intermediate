from collections import namedtuple


# Defining namedtuple structure
student = namedtuple("student",["name", "country", "score"])

# creating instances
Angel = student("Angel Mike", "Nigeria", 85)
John = student("John Jim", "Ghana", 72)

# Accessing by name
print(Angel.name)
print(Angel.score)

# Accessing by index
print(John[0])



