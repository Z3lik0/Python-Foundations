#!/usr/bin/env python3

# Implement this class. Stick to the naming that is introduced in the
# UML diagram. Do not change the class name or the method signatures
# or the automated grading won't work.

from combustion_car import CombustionCar
from electric_car import ElectricCar

class HybridCar(CombustionCar,ElectricCar):

    def __init__(self, gas_capacity, gas_per_100km, battery_size, battery_range_km):
        CombustionCar.__init__(self, gas_capacity,gas_per_100km)
        ElectricCar.__init__(self, battery_size, battery_range_km)
        self.combustion = False
        self.electric = True
        self.switch_to_electric()

    def switch_to_combustion(self):
        self.combustion = True
        self.electric = False

    def switch_to_electric(self):
        self.electric = True
        self.combustion = False

    def get_remaining_range(self):
      return CombustionCar.get_remaining_range(self) + ElectricCar.get_remaining_range(self)

    def drive(self, dist):
        #checking input
        if not isinstance(dist,(int,float)): 
            raise Warning ("Enter a proper distance, knobhead")
        #out of range for the combined systems
        remaining_range = self.get_remaining_range()
        if remaining_range < dist:  
            self.battery_charge = 0.0
            self.gas_tank = 0.0
            self.remaining_range = 0.0
            raise Warning(f"Now you're out of fuel and out of battery. Remaining distance: {dist-self.get_remaining_range()}")
        #combustion first
        if self.combustion: 
            c_range = CombustionCar.get_remaining_range(self)
            if c_range >= dist:
                CombustionCar.drive(self,dist)
            else: 
                r_range = dist - c_range
                CombustionCar.drive(self,c_range)
                ElectricCar.drive(self, r_range)

        if self.electric:
            e_range = ElectricCar.get_remaining_range(self)
            if e_range >= dist:
                ElectricCar.drive(self, dist)
            else:
                r_range = dist - e_range
                ElectricCar.drive(self,e_range)
                CombustionCar.drive(self,r_range)

# if __name__ == "__main__":

    # h = HybridCar(40.0, 8.0, 25.0, 500.0)
    # print(h.get_remaining_range())
    # h.switch_to_combustion()

    # print(h.get_gas_tank_status(), # (0.0, 40.0)
    # h.get_battery_status()) # (20.0, 25.0)

    # h.drive(600.0) # depletes fuel, auto-switch
    # print(
    # h.get_gas_tank_status(), # (0.0, 40.0)
    # h.get_battery_status()) # (20.0, 25.0)