# Common parent class
class Vehicle:
    def start(self):
        print("Vehicle started")

# Child class 1 inheriting from Vehicle
class Car(Vehicle):
    pass

# Child class 2 inheriting from Vehicle
class Bike(Vehicle):
    pass

car = Car()
bike = Bike()
car.start()   # Output: Vehicle started
bike.start()  # Output: Vehicle started