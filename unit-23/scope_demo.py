#Local variable accessed correctly inside a function
border = ("-" *9)
def scope():
    x = 20
    print(x)
scope()
print(border)

#Global variable read inside a function
x = 100
def glo_bal():
    x = 30
    print(f"Inside function: {x}")
glo_bal()
print(f"Outside function: {x}")
print(border)

#Global variable read inside a function
x = 100
def glo_bal():
    global x
    x = 30
    print(f"Inside function: {x}")
glo_bal()
print(f"Outside function: {x}")
print(border)

