origin = ("Africa", "Nigeria", "Akwaibom", "Esdien udim", "Adiasim")

print(origin)

continent, country, state, lga, clan = origin
print(f"Continent: {continent}")
print(f"Country: {country}")
print(f"State: {state}")
print(f"L.G.A: {lga}")
print(f"Clan: {clan}")

# swapping two variables
a = 20
b = 40
print(f"Before swap: a={a}, b={b}")
a, b = b, a
print(f"After swap: a={a}, b={b}")

print("Akwaibom" in origin)
print("uyo" in origin)
