class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Demonstration of polymorphism
vehicles = [Car(), Plane()]
for vehicle in vehicles:
    vehicle.move()