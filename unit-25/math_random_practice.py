#import math operation
import math

border = ("-" *12)

print(f"Math.pi: {math.pi}")
print(f"Math.sqrt(25): {math.sqrt(25)}")
print(f"Math.pow(2, 8): {math.pow(2, 8)}")
print(f"Math.ceil(9.5): {math.ceil(9.5)}")
print(f"Math.floor(9.5): {math.floor(9.5)}")
print(border)

#import random operation
import random

states = ["Lagos", "Rivers", "Akwaibom", "Abia", "Delta"]

print(f"Random.choice: {random.choice(states)}")
#print(random.choice(states))


random.shuffle(states)
print(f"States shuffle: {states}")
print(border)

print(f"Random.randint (1, 50): {random.randint(1, 50)}")




