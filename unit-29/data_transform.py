# raw names with inconsistence capitalisation & whitespace
raw_names = [
    "Saviour ISIDORE  ",
    " IME frank",
    "Edionema AKAN",
    "KUBIAT assian",
    " Ubok Obong "
]
# clean and format names using conprehension and method chaining
cleaned_names = [name.strip().title() for name in raw_names]

print("Original names:")
print(raw_names)

print("\nCleaned names:")
print(cleaned_names)

# convert distances from kilometers to miles
distances_km = [5, 10, 15, 20, 25]
distances_miles = [round(km * 0.621371, 2) for km in distances_km]

print("\nDistances in Kilometers:")
print(distances_km)

print("\nDistances in Miles:")
print(distances_miles)




