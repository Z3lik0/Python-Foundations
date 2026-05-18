#!/usr/bin/env python3

# Implement this class. Stick to the naming that is introduced in the
# UML diagram. Do not change the class name or the method signatures
# or the automated grading won't work.
from car import Car

class ElectricCar(Car):

    def __init__(self, battery_size, battery_range_km):
        super(Car,self).__init__()
        if not isinstance(battery_size,(int,float)) or not isinstance(battery_range_km,(int,float)) or battery_size < 0 or battery_range_km < 0:
            self.battery_size = 0
            self.battery_range_km = 0
            self.battery_charge = 0    
            raise Warning 
        else:
            self.battery_size = float(battery_size)
            self.battery_range_km = float(battery_range_km)
            self.battery_charge = float(battery_size)


    def charge(self, kwh):
        if not isinstance(kwh, (float,int)) or kwh < 0:
            self.battery_charge = 0
            raise Warning("Enter a valid number..")
        if self.battery_charge + kwh > self.battery_size:
            raise Warning(f"Sir, you're clearly overcharging this battery. Please stop.")
        else: 
            self.battery_charge += abs(kwh) 

    def get_battery_status(self):
        return (self.battery_charge, self.battery_size)

    def get_remaining_range(self):
        km_per_kwh = (self.battery_range_km/self.battery_size) * self.battery_charge
        return km_per_kwh

    def drive(self, dist):
        if not isinstance(dist,(float, int)) or dist < 0:
            raise Warning
        dist = float(dist)

        if dist > self.get_remaining_range():
            self.battery_charge = 0
            raise Warning(f"Well I guess you'll be stuck. You're out of charge. Your destination is out of range by {dist - self.battery_range_km}!")
        elif dist <= self.get_remaining_range():
            self.battery_charge -= dist*(self.battery_charge/self.battery_range_km)

if __name__ == "__main__":

    e = ElectricCar(25.0, 500.0)
    
    e.drive(100.0)
    print(e.battery_charge) #- 1/5 = 20
    e.charge(2.0)
    print(e.get_battery_status())# (22.0, 25)
    print(e.get_remaining_range())