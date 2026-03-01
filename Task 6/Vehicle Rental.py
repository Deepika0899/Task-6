class Vehicle:
    def __init__(self, model, rate):
        self.model = model
        self.rate = rate

    def calculate_rental(self, days):
        return self.rate * days


class Car(Vehicle):
    def calculate_rental(self, days):
        return self.rate * days + 500


class Bike(Vehicle):
    def calculate_rental(self, days):
        return self.rate * days


class Truck(Vehicle):
    def calculate_rental(self, days):
        return self.rate * days + 1000


v1 = Car("Toyota", 2000)
v2 = Bike("Yamaha", 800)
v3 = Truck("Tata", 5000)

for v in [v1, v2, v3]:
    print(v.model, v.calculate_rental(3))