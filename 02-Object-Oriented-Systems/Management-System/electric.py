#!/usr/bin/env python3

# Implement this class. Stick to the naming that is introduced in the
# UML diagram. Do not change the class name or the method signatures
# or the automated grading won't work.

from car import Car

class ElectricCar(Car):

    def __init__(self, battery_size, battery_range_km):
        self.battery_max = battery_size
        self.battery_charge = battery_size
        self.battery_range_km = battery_range_km
        self.battery_per_km = battery_size / battery_range_km

    def charge(self, kwh):
        cap = self.battery_max - self.battery_charge
        if kwh <= cap:
            self.battery_charge += kwh
        else:
            raise Warning("You're overcharging. Slow down.")
        return 

    def get_battery_status(self):
        return (self.battery_charge, self.battery_max)

    def get_remaining_range(self):
        return self.battery_range_km

    def drive(self, dist):
        if dist >= self.get_remaining_range():
            self.battery_charge = 0
            raise Warning("Your battery is depleted.")
        else:
            self.battery_charge -= dist * self.battery_per_km
