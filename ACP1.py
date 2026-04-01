class Vehicle:
    def start(self):
        pass
    
    def drive(self):
        pass


class BMW(Vehicle):
    def start(self):
        return "BMW started"
    
    def drive(self):
        return "BMW driving"


class Ferrari(Vehicle):
    def start(self):
        return "Ferrari started"
    
    def drive(self):
        return "Ferrari driving"


# Polymorphism in action
vehicles = [BMW(), Ferrari()]

for vehicle in vehicles:
    print(vehicle.start())
    print(vehicle.drive())
    print()