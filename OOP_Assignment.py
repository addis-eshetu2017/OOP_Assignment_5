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
