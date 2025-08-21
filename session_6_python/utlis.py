from pet_model import Pet

def save_pets(filename, pets):
    with open(filename, "w") as file:
        for pet in pets:
            file.write(pet.to_csv() + "\n")

def load_pets(filename):
    pets = []
    try:
        with open(filename, "r") as file:
            for line in file:
                pets.append(Pet.from_csv(line))
    except FileNotFoundError:
        print("File not found.")
    return pets