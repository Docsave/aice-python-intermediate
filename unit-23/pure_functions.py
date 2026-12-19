running_total = 0
def pure_discount(price, discount):
    final_price = price - (price * discount / 100)
    return final_price

def impure_discount(price, discount):
    global running_total
    final_price = price - (price * discount / 100)
    running_total += final_price
    return final_price

print(f"PURE FUNCTION")
print(f"Final Price:", pure_discount(10000, 10))
print(f"Final Price:", pure_discount(10000, 20))
print(f"Final Price:", pure_discount(10000, 30))

print(f"IMPURE FUNCTION")
print(f"Final Price:", impure_discount(10000, 10))
print(f"Final Price:", impure_discount(10000, 20))
print(f"Final Price:", impure_discount(10000, 30))

print(f"Running Total:", running_total)

