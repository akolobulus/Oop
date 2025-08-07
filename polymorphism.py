# Base class (optional but helpful for polymorphism)
class Vehicle:
    def move(self):
        pass  # This will be overridden in child classes

# Car class
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Plane class
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Boat class
class Boat(Vehicle):
    def move(self):
        print("Sailing 🚢")

# Create a list of different vehicles
vehicles = [Car(), Plane(), Boat()]

# Loop through each vehicle and call move()
for vehicle in vehicles:
    vehicle.move()
