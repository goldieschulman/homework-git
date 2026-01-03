class Vehicle:
    def __init__(self, max_speed, mileage, seating_capacity):
        self.max_speed = max_speed
        self.mileage = mileage
        self.seating_capacity = seating_capacity
    def color(self):
        return "white"
    def far (self):
        return self.seating_capacity*100



class Bus(Vehicle):
    def __init__(self, max_speed, mileage):
        super().__init__(max_speed, mileage,50)
    def far (self):
        return super().far()+50



