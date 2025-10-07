# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def power_on(self):
        return f"{self.brand} {self.model} is now ON."

    def power_off(self):
        return f"{self.brand} {self.model} is now OFF."

# Child class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)
        self.os = os
        self.storage = storage

    def make_call(self, contact):
        return f"Calling {contact} using {self.brand} {self.model}..."

    def take_photo(self):
        return f"{self.brand} {self.model} takes a stunning photo!"

# Creating objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", "256GB")
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", "128GB")

# Using methods
print(phone1.power_on())
print(phone1.make_call("Denning"))
print(phone2.take_photo())
print(phone2.power_off())
