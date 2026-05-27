class Dog:
    animal = "Canine"
    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour
dog1 = Dog(breed="Golden Retriever", colour="Golden")
dog2 = Dog(breed="German Shepard", colour="Black and Tan")
print(f"Dog1: {dog1.breed}, Colour: {dog1.colour}, Animal type: {Dog.animal}")
print(f"Dog2: {dog2.breed}, Colour: {dog2.colour}, Animal type: {Dog.animal}")