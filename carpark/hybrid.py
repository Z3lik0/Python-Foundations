#!/usr/bin/env python3

# Implement this class. Stick to the naming that is introduced in the
# UML diagram. Do not change the class name or the method signatures
# or the automated grading won't work.

from combustion import CombustionCar
from electric import ElectricCar

class HybridCar(CombustionCar, ElectricCar):

    def __init__(self, gas_capacity, gas_per_100km, battery_size, battery_range_km):
        CombustionCar.__init__(self, gas_capacity, gas_per_100km)
        ElectricCar.__init__(self, battery_size, battery_range_km)
        self.electric = True
        self.combustion = False

    def switch_to_combustion(self):
        self.electric = False
        self.combustion = True

    def switch_to_electric(self):
        self.electric = True
        self.combustion = False

    def get_remaining_range(self):
        return ElectricCar.get_remaining_range(self) + CombustionCar.get_remaining_range(self)
    
    def switch(self):
        if self.electric:
            self.switch_to_combustion()
        if self.combustion:
            self.switch_to_electric

    def drive(self, dist):
        if self.get_remaining_range() < dist:
            raise Warning
        if self.combustion:
            try:
                CombustionCar.drive(self,dist)
            except Warning:
                self.switch()
                ElectricCar.drive(self, dist)
        elif self.electric:
            try:
                CombustionCar.drive(self,dist)
            except Warning:
                self.switch()
                ElectricCar.drive(self, dist)

    def drive(self, dist):
            if dist > self.get_remaining_range():
                self._gas_cur = 0
                self._battery_cur = 0
                raise Warning("Distance is too far, even with tank+battery combined!")
            
            if self.electric:
                e = ElectricCar.get_remaining_range(self)
                if dist > e:
                    ElectricCar.drive(self, e)
                    self.switch_to_combustion()
                    CombustionCar.drive(self, dist - e)
                else:
                    ElectricCar.drive(self, dist)
            else:
                c = CombustionCar.get_remaining_range(self)
                if dist > c:
                    CombustionCar.drive(self, c)
                    self.switch_to_electric()
                    ElectricCar.drive(self, dist - c)
                else:
                    CombustionCar.drive(self, dist)


            

       


h = HybridCar(40.0, 8.0, 25.0, 500.0)
h.switch_to_combustion()
h.drive(600.0) # depletes fuel, auto-switch
print(h.get_gas_tank_status())  # (0.0, 40.0)
print(h.get_battery_status())  # (20.0, 25.0)

