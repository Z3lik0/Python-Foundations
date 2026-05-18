#!/usr/bin/env python3

# Implement this class. Stick to the naming that is introduced in the
# UML diagram. Do not change the class name or the method signatures
# or the automated grading won't work.

from car import Car

class CombustionCar(Car):
    def __init__(self, gas_capacity, gas_per_100km):
        self.c_max = gas_capacity
        self.gas_per_km = gas_per_100km / 100
        self.c = gas_capacity
   

    def fuel(self, f):
        space_left = self.c_max - self.c
        if f > space_left:
            raise Warning ("You're overfilling.")
        else: 
            self.c += f
        
    def get_gas_tank_status(self):
        return (self.c, self.c_max)

    def get_remaining_range(self):
        return self.c / self.gas_per_km
    
    def __gas_used(self, dist):
        return dist * self.gas_per_km

    def drive(self, dist):
        if dist <= self.get_remaining_range():
            self.c -= self.__gas_used(dist)
        elif dist >= self.get_remaining_range():
            self.c = 0 
            raise Warning("Gas tank is fully depleted through driving.")
    
