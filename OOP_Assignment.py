# Part 1: Designing Your Own Class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def make_call(self, contact):
        return f"{self.brand} {self.model} is calling {contact}."

    def check_battery(self):
        return f"Battery life remaining: {self.battery_life} hours"

class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, battery_life, camera_megapixels):
        super().__init__(brand, model, battery_life)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        return f"Taking a photo with {self.camera_megapixels}MP camera."

# Creating an instance of Smartphone
phone1 = Smartphone("Apple", "iPhone 14", 20)
print(phone1.make_call("John"))
print(phone1.check_battery())

# Creating an instance of SmartphoneWithCamera
phone2 = SmartphoneWithCamera("Samsung", "Galaxy S22", 18, 108)
print(phone2.make_call("Alice"))
print(phone2.take_photo())

# Part 2: Polymorphism Challenge
class Animal:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

class Dog(Animal):
    def move(self):
        return "Running 🐕"

class Fish(Animal):
    def move(self):
        return "Swimming 🐟"

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

# Creating instances of Animal classes
dog = Dog()
fish = Fish()

# Creating instances of Vehicle classes
car = Car()
plane = Plane()

# Demonstrating polymorphism
for creature in (dog, fish):
    print(creature.move())

for vehicle in (car, plane):
    print(vehicle.move())

