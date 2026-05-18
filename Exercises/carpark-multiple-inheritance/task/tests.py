#!/usr/bin/env python3
import os
import unittest
from combustion_car import CombustionCar
from electric_car import ElectricCar
from hybrid_car import HybridCar

TestCase = unittest.TestCase

current_directory = os.getcwd()
print(f"Current Directory: {current_directory}")

class TestCombustion(TestCase):

    #initialization tests

    def test_comb_remaining_range(self):
        c = CombustionCar(40.0, 8.0)
        self.assertAlmostEqual(500.0, c.get_remaining_range(), delta=0.001)

    def test_comb_drive(self):
        c = CombustionCar(40.0, 8.0)
        c.drive(25.0)
        self.assertAlmostEqual(38.0, c.get_gas_tank_status()[0], delta=0.001)

    def test_non_float_intitalize(self):
        with self.assertRaises(Warning):
            c = CombustionCar('Hello', 30.0)

    def test_negative_float_intitalize(self):
        with self.assertRaises(Warning):
            c = CombustionCar(-40.0, 30)

    #driving function tests

    def test_negative_driving_distance(self):
        c = CombustionCar(40.0, 8.0)
        with self.assertRaises(Warning):
            c.drive(-30.0)

    def test_invalid_driving_distance(self):
        c = CombustionCar(40.0, 8.0)
        with self.assertRaises(Warning):
            c.drive('meow')

    def test_running_out_of_fuel(self):
        c = CombustionCar(40.0, 8.0)
        with self.assertRaises(Warning):
            c.drive(700)
    
    #fueling tests

    def test_negative_refueling(self):
        c = CombustionCar(40.0, 8.0)
        with self.assertRaises(Warning):
            c.fuel(-3.0)

    def test_invalid_char_refueling(self):
        c = CombustionCar(40.0, 8.0)
        with self.assertRaises(Warning):
            c.fuel('cat')

    def test_overfilling_gas_test(self):
        c = CombustionCar(50.0,10.0)
        with self.assertRaises(Warning):
            c.fuel(60.0)

class TestElectric(TestCase):
    #get_remaining_range function

    def test_elect_remaining_range(self):
        e = ElectricCar(25,500)
        self.assertAlmostEqual(500.0, e.get_remaining_range(), delta = 0.001)

    def test_elect_drive(self):
        e = ElectricCar(25, 500)
        e.drive(100)
        self.assertAlmostEqual(20.0, e.get_battery_status()[0], delta = 0.001)
        e.charge(2.0)
        self.assertAlmostEqual(22.0, e.get_battery_status()[0],delta = 0.001)
    
    def test_valid_initialization(self):
        e = ElectricCar(25.0, 500.0)
        self.assertAlmostEqual(500.0, e.get_remaining_range(), delta=0.001)

    def test_negative_battery_size(self):
        with self.assertRaises(Warning):
            e = ElectricCar(-25.0, 500.0)

    def test_negative_range(self):
        with self.assertRaises(Warning):
            e = ElectricCar(25.0, -500.0)

    # Charging tests
    def test_valid_charging(self):
        e = ElectricCar(25.0, 500.0)
        e.drive(100)
        e.charge(2.0)
        self.assertAlmostEqual(22.0, e.get_battery_status()[0], delta=0.001)

    def test_negative_charging_amount(self):
        e = ElectricCar(25.0, 500.0)
        with self.assertRaises(Warning):
            e.charge(-2.0)

    def test_invalid_char_charging(self):
        e = ElectricCar(25.0, 500.0)
        with self.assertRaises(Warning):
            e.charge('cat')

    # Driving tests
    def test_valid_driving(self):
        e = ElectricCar(25.0, 500.0)
        e.drive(100.0)
        self.assertAlmostEqual(20.0, e.get_battery_status()[0], delta=0.001)

    def test_negative_driving_distance(self):
        e = ElectricCar(25.0, 500.0)
        with self.assertRaises(Warning):
            e.drive(-30.0)

    def test_invalid_char_driving_distance(self):
        e = ElectricCar(25.0, 500.0)
        with self.assertRaises(Warning):
            e.drive('meow')

    def test_battery_depletion_during_driving(self):
        e = ElectricCar(25.0, 500.0)
        with self.assertRaises(Warning):
            e.drive(700.0)

    #hybrid cars

class TestHybrids(TestCase):

    def test_hybrid_remaining_range_after_init(self):
        h = HybridCar(40.0, 4.0, 25.0, 500.0)
        self.assertAlmostEqual(1500, h.get_remaining_range(), delta=0.001)

    def test_hybrid_initial_mode(self):
        h = HybridCar(40.0, 8, 25.0, 500.0)
        actual = h.get_remaining_range()
        expected = 1000
        self.assertAlmostEqual(actual, expected, delta = 0.001)
   
    # Initialization tests
    def test_valid_initialization(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        self.assertAlmostEqual(1000.0, h.get_remaining_range(), delta=0.001)

    def test_invalid_combustion_params(self):
        with self.assertRaises(Warning):
            h = HybridCar('Hello', 8.0, 25.0, 500.0)

    def test_invalid_electric_params(self):
        with self.assertRaises(Warning):
            h = HybridCar(40.0, 8.0, 'world', 500.0)

    # Switching modes tests
    def test_switch_to_combustion(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        h.switch_to_combustion()
        self.assertAlmostEqual(1000, h.get_remaining_range(), delta=0.001)

    def test_switch_to_electric(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        h.switch_to_electric()
        self.assertAlmostEqual(1000, h.get_remaining_range(), delta=0.001)

    # Driving tests
    def test_driving_in_combustion_mode(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        h.switch_to_combustion()
        h.drive(100.0)
        self.assertAlmostEqual(32.0, h.get_gas_tank_status()[0], delta=0.001)

    def test_driving_in_electric_mode(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        h.switch_to_electric()
        h.drive(100.0)
        self.assertAlmostEqual(20.0, h.get_battery_status()[0], delta=0.001)

    def test_auto_switch_on_fuel_depletion(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        h.switch_to_combustion()
        h.drive(600.0)
        self.assertAlmostEqual(0.0, h.get_gas_tank_status()[0], delta=0.001)
        self.assertAlmostEqual(20.0, h.get_battery_status()[0], delta=0.001)

    def test_auto_switch_on_battery_depletion(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        h.switch_to_combustion()
        with self.assertRaises(Warning):
            h.drive(2000)


    def test_warning_on_both_modes_depletion(self):
        h = HybridCar(40.0, 8.0, 25.0, 500.0)
        with self.assertRaises(Warning):
            h.drive(2000.0)

    # This current test suite only contains very basic test cases. By now,
    # you have some experience in writing test cases. We strongly encourage
    # you to implement further test cases. The additional tests can be run via
    # 'Test&Run' in ACCESS. These tests won't affect the grading of your solution
    # directly, but they can help you with identifying relevant corner cases
    # that you have to consider in your implementation.

    # This current test suite only contains very basic test cases. By now,
    # you have some experience in writing test cases. We strongly encourage
    # you to implement further test cases. The additional tests can be run via
    # 'Test&Run' in ACCESS. These tests won't affect the grading of your solution
    # directly, but they can help you with identifying relevant corner cases
    # that you have to consider in your implementation.

# cd path/to/your/tests
# python3 -m unittest discover -v
if __name__ == "__main__":
    unittest.main()
