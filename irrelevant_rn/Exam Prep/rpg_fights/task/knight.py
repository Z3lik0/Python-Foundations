#!/usr/bin/env python3

# Implement this class. Extend Character and adopt the combat
# mechanics that are defined in the description. Do not change the
# class name and stick to the method signatures of Character
# or the automated grading won't work.

from character import Character

class Knight(Character):
    def __init__(self, name, lvl):
        super().__init__(name, lvl)
        

    def _take_magical_damage(self, amount):
        return super()._take_magical_damage(amount)
    
    def _take_physical_damage(self, amount):
        return super()._take_physical_damage(amount)
    
