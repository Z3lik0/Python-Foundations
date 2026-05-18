#!/usr/bin/env python3

# Implement this class. Stick to the naming that is introduced in the
# UML diagram. Do not change the class name or the method signatures
# or the automated grading won't work.

from car import Car
class CombustionCar(Car):

    def __init__(self, gas_capacity, gas_per_100km):
        super(Car,self).__init__()
        if not isinstance(gas_capacity,(int,float)) or not isinstance(gas_per_100km,(float,int)):
            self.gas_capacity = 0
            self.gas_per_100km = 0
            self.gas_tank = 0
            self.remaining_range = 0
            raise Warning("Those cannot be non-numerical. Do better than: Gas capacity: {gas_capacity}, Gas per 100km {gas_per_100km}")
        elif gas_capacity > 0 and gas_per_100km > 0:
            self.gas_capacity = float(gas_capacity)
            self.gas_per_100km = float(gas_per_100km)
            self.gas_tank = self.gas_capacity
            self.remaining_range = gas_capacity / gas_per_100km * 100
        else:
            raise Warning("Parameters cannot be non-numerical or zero. Do those seem like valid choices???\n\n Gas capacity: {gas_capacity}, Gas per 100km {gas_per_100km}")

    

    def fuel(self, f):
        if not isinstance(f, (float,int)) or f < 0:
            self.gas_tank = 0
            raise Warning
        f = float(f)
        if f + self.gas_tank > self.gas_capacity:
            raise Warning("You're overfilling!")
        elif f >= 0 and f + self.gas_tank <= self.gas_capacity:
            self.gas_tank = self.gas_tank + f

    def get_gas_tank_status(self):
        return (self.gas_tank, self.gas_capacity)

    def get_remaining_range(self):
        """returns how far the car could still drive"""
        return self.gas_tank / self.gas_per_100km * 100

    def drive(self, dist):
        if not isinstance(dist,(float,int)) or dist < 0:
            raise Warning
        dist = float(dist)
        if dist > self.get_remaining_range():
            self.gas_tank = 0
            raise Warning(f"Your fuel is depleted.\n\nDestination is out of range by {dist - self.remaining_range} km.")
        elif dist <= self.get_remaining_range(): 
            # adjust gas tank
            gas_used = self.gas_per_100km/ 100 * dist 
            self.gas_tank = self.gas_tank - gas_used


if __name__ == "__main__": # Do not change this line, it could affect the grading

    c = CombustionCar('40.0', 8.0)
    print(c.get_gas_tank_status()) #40
    print(c.get_remaining_range()) # 500
    
    print(c.drive(25.0)) 
    print(c.get_remaining_range()) # 475
    print(c.get_gas_tank_status()) # (38.0, 40.0)
    print(c.drive(1000.0)) # fuel is depleted, Warning raised