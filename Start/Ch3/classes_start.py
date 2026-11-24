# LinkedIn Learning Python course by Joe Marini
# Example file for working with classes
#
class Vehicle:
  def __init__(self, bodystyle):
    self.bodystyle = bodystyle
  
  def drive(self, speed):
    self.speed = speed

class Car(Vehicle):
  def __init__(self, enginetype):
    super().__init__("Car")
    self.wheels = 4
    self.doors = 4
    self.engine = enginetype

  def drive(self, speed):
    super().drive(speed)
    print("Driving my", self.engine, "car at", self.speed)

class Motorcycle(Vehicle):
  def __init__(self, enginetype, has_sidecar):
    super().__init__("Motorcycle")
    if has_sidecar:
      self.wheels = 3
    else:
      self.wheels = 2
    self.doors = 0
    self.engine = enginetype
  
  def drive(self, speed):
    super().drive(speed)
    print("Driving my", self.engine, "motorcycle at", self.speed)

car1 = Car("gas")
car2 = Car("electric")
mc1 = Motorcycle("gas", True)
mc2 = Motorcycle("electric", False)

print(car1.engine)
print(car2.doors)
print(mc1.engine)
print(mc2.engine)
car1.drive(30)
car2.drive(40)
mc1.drive(50)
mc2.drive(60)