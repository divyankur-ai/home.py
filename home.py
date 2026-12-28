class vehicles():
    def __init__(self, name, mileage, max_speed,):
        self.name = name
        self.mileage = mileage
        self.max_speed = max_speed
class bus(vehicles):
    pass
car_bus = bus("race", 7, 120)
print("vehicle name:", car_bus, "speed:", car_bus.mileage, "max_speed",
car_bus.max_speed)