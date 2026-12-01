

names = ["Farrell", "Omar", "Ryn"]

pet_names = [["Pepper", "Roxie", "Buster"],
             ["berrie", "Thunder", "Joe", "Molasses"],
             ["Oakley", "Ralph", "Steve"]]

for pets_list in pet_names:
    count = 0
    for pet_name in pets_list:
        count += 1
    print("Somebody", "has", count, "pets. And their favorite one is unclear")