# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/

###################################################################
# OOP Exercise 1: Create a Class with instance attributes
# Write a Python program to create a Vehicle class with max_speed and mileage instance attributes.
class Vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

modelX = Vehicle(240, 18)
print(modelX.max_speed, modelX.mileage)

###################################################################
# OOP Exercise 2: Create a Vehicle class without any variables and methods
class Vehicle:
    pass

model0 = Vehicle()
print(model0)

###################################################################
# OOP Exercise 3: Create a child class Bus that will inherit all 
# of the variables and methods of the Vehicle class
class Vehicle:

    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle):
    pass

sch_bus = Bus("School Volvo", 180, 12)
print("Vehicle Name:", sch_bus.name, "Speed:", sch_bus.max_speed, "Mileage:", sch_bus.mileage)

###################################################################
# OOP Exercise 4: Class Inheritance
# Create a Bus class that inherits from the Vehicle class. 
# Give the capacity argument of Bus.seating_capacity() a default value of 50.
class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

    def seating_capacity(self, capacity):
        return f"The seating capacity of a {self.name} is {capacity} passengers"
class Bus(Vehicle):
    def seating_capacity(self, capacity=50):
        return super().seating_capacity(capacity)

new_bus = Bus("School Volvo", 180, 12)
print(new_bus.seating_capacity())

###################################################################
# OOP Exercise 5: Define a property that must have the same value for every class instance (object)
# Define a class attribute”color” with a default value white. I.e., Every Vehicle should be white.
class Vehicle:
    # Class attribute
    COLOR = "white"

    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle):
    pass

class Car(Vehicle):
    pass

bus5 = Bus("School Volvo", 180, 12 )
car5 = Car('Audi Q5', 240, 18)

print(f"Color: {bus5.COLOR}, Vehicle name: {bus5.name}, Speed: {bus5.max_speed}, Mileage: {bus5.mileage}")
print(f"Color: {car5.COLOR}, Vehicle name: {car5.name}, Speed: {car5.max_speed}, Mileage: {car5.mileage}")

###################################################################
# OOP Exercise 6: Class Inheritance 
# Create a Bus child class that inherits from the Vehicle class. The default fare charge for any vehicle is its 
# seating capacity multiplied by 100 (seating capacity * 100).

# If the vehicle is a Bus instance, we need to add an extra 10% to the full fare as a maintenance charge.
# Therefore, the total fare for a Bus instance will be the final amount, calculated as total fare plus 10% of 
# the total fare. (final amount = total fare + 10% of the total fare.)
# Note: The bus seating capacity is 50, so the final fare amount should be 5500.
class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):
    def fare(self):
        amount = super().fare()
        amount += amount * 0.1
        return amount

School_bus = Bus("School Volvo", 12, 50)
print("Total Bus fare is:", School_bus.fare())

###################################################################
# OOP Exercise 7: Check type of an object
# Write a program to determine which class a given Bus object belongs to.
class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

class Bus(Vehicle):
    pass

School_bus = Bus("School Volvo", 12, 50)

# Python's built-in type()
print(type(School_bus))

###################################################################
# OOP Exercise 8: Determine if School_bus is also an instance of the Vehicle class
class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

class Bus(Vehicle):
    pass

School_bus = Bus("School Volvo", 12, 50)

# check
print(isinstance(School_bus, Vehicle))

###################################################################
# OOP Exercise 9: Check object is a subclass of a particular class
# Write a code to check the following:
# Dog is a subclass of Animal? –> True
# Animal is a subclass of Dog? –> False
# Cat is a subclass of Animal? –> False
# Puppy is a subclass of Animal –> True
class Animal:
    pass

class Dog(Animal):
    pass

class Puppy(Dog):
    pass

class Cat:
    pass

# check
print(f"Dog is a subclass of Animal? –> {issubclass(Dog, Animal)}")
print(f"Animal is a subclass of Dog? –> {issubclass(Animal, Dog)}")
print(f"Cat is a subclass of Animal? –> {issubclass(Cat, Animal)}")
print(f"Puppy is a subclass of Animal –> {issubclass(Puppy, Animal)}")

###################################################################
# OOP Exercise 10: Calculate the area of different shapes using OOP
# You have given a Shape class and subclasses Circle  and Square. The parent class (Shape) has a area() method.
# Now, Write a OOP code to calculate the area of each shapes (each subclass must write its own implementation of area() 
# method to calculates its area).
class Shape:
    def area(self):
        raise NotImplementedError("Area method must be implemented by subclasses")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return (3.142 * self.radius**2)

class Square(Shape): # Overriding the area method
    def __init__(self, side):
        self.side = side
    def area(self):
        return (self.side**2)

# Example of polymorphism
shapes = [Circle(5), Square(7), Circle(3)]

for shape in shapes:
    print(shape.area())  # Output: 78.53975, 49, 28.27431
