from Roomie.inheritance import Roomie

class Furniture(Roomie):
    def __init__(self, name, power_lvl = 0.01):
        self.name = name
        self.power_lvl = power_lvl
        self.__loss_streak = 0 #consecutive losses 
        self.__win_streak = 0 #consecutive wins
    
    def __str__(self):
        return f"{self.name} is usually {self.power_lvl} strong."

    def __eq__(self, other):
        if not isinstance(other, Roomie):
            return NotImplemented
        elif self.current_power() == other.current_power():
            return True
        else: 
            return False
    def __lt__(self, other): 
        if not isinstance(other, Roomie):
            return NotImplemented
        elif self.current_power() < other.current_power():
            return True
        else: 
            False
    def __gt__(self, other):
        if not isinstance(other, Roomie):
            return NotImplemented
        elif self.current_power() > other.current_power():
            return True
        else:
            return False
        
    def current_power(self):
        if self.__loss_streak == 0 and self.__win_streak == 0:
            return self.power_lvl
        #bonus losing streak
        if self.__loss_streak > 0:
            return self.power_lvl + (self.__loss_streak * 0.1)
        #bonus winning streak
        elif self.__win_streak > 0:
            return self.power_lvl  + (self.__win_streak * 0.1)
        
    def fight(self, other):
        if not isinstance(other, Furniture):
            raise Warning("Well, this is a Roomies only game and you're trying to compare a non Roomie.")
        else: 
            if self > other:
                self.__loss_streak = 0
                self.__win_streak += 1

                other.__loss_streak += 1
                other.__win_streak = 0
                return (f"Hey! {self.name} is this rounds winner!\n{self.name} is {self.current_power()} strong and beat {other.name} ({other.current_power()})")
            else:
                self.__loss_streak =+ 1
                self.__win_streak = 0

                other.__loss_streak = 0
                other.__win_streak += 1
                return (f"Unfortunately {self.name} has lost this round. \n{other.name} is {other.current_power()} strong and beat {self.name} ({self.current_power()})")


