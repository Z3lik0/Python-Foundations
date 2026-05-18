from Roomie.inheritance import Roomie

class PotentialRoomie(Roomie):
    def __init__(self, name: str, power_lvl: int, kind: str, cuteness_lvl: int, catchphrase:str):
        self.name = name
        self.power_lvl = power_lvl
        self.kind = kind
        self.catchphrase = catchphrase
        self.cuteness_lvl = cuteness_lvl
        self.__win_streak = 0
        self.__loss_streak = 0

    def __eq__ (self, other):
        if not isinstance(other, PotentialRoomie):
            return NotImplemented
        elif self.cuteness_lvl == other.cuteness_lvl:
            return True
    
    def __gt__ (self, other):
        if not isinstance(other, PotentialRoomie):
            return NotImplemented
        elif self.cuteness_lvl > other.cuteness_lvl:
            return True
        
    def __lt__ (self, other):
        if not isinstance(other, PotentialRoomie):
            return NotImplemented
        elif self.cuteness_lvl < other.cuteness_lvl:
            return True
    
    def cuter_than(self, other):
        if not isinstance(other, PotentialRoomie):
           if not isinstance(other, Roomie):
               raise Warning("Well, this is a Roomies only game and you're trying to compare a non Roomie.")
        else: 
            if self > other:
                self.__loss_streak = 0
                self.__win_streak += 1

                other.__loss_streak += 1
                other.__win_streak = 0
                return (f"Hey! {self.name} is this rounds winner!\n{self.name} is {self.cuteness_lvl()} cute and beat {other.name} ({other.cuteness_lvl()})")
            else:
                self.__loss_streak =+ 1
                self.__win_streak = 0

                other.__loss_streak = 0
                other.__win_streak += 1
                return (f"Unfortunately {self.name} has lost this round. \n{other.name} is {other.cuteness_lvl()} cute and beat {self.name} ({self.cuteness_lvl()})")
    
    def current_power(self):
            if self.__loss_streak == 0 and self.__win_streak == 0:
                return self.power_lvl
            #bonus losing streak
            if self.__loss_streak > 0:
                return self.power_lvl + (self.__loss_streak * 0.1)
            #bonus winning streak
            elif self.__win_streak > 0:
                return self.power_lvl + (self.__win_streak * 0.1)

    def fight(self, other):
        if not isinstance(other, PotentialRoomie):
            raise Warning("Well, this is a PotentialRoomies only game and you're trying to compare a non-PotentialRoomie.")
        else: 
            if self.power_lvl > other.power_lvl:
                self.__loss_streak = 0
                self.__win_streak += 1

                other.__loss_streak += 1
                other.__win_streak = 0
                return (f"------------------------------------------\nHey! {self.name} is this rounds winner!\n{self.name} is {self.current_power()} strong and beat {other.name} ({other.current_power()})\n     {self.name}: '{self.catchphrase}\n------------------------------------------\n")
            else:
                self.__loss_streak =+ 1
                self.__win_streak = 0

                other.__loss_streak = 0
                other.__win_streak += 1
                return (f"------------------------------------------\nUnfortunately {self.name} has lost this round. \n{other.name} is {other.current_power()} strong and beat {self.name} ({self.current_power()}).\n     {self.name}: '{other.catchphrase}'\n------------------------------------------\n")
froggo = PotentialRoomie(name = "Froggo", power_lvl= 10, cuteness_lvl= 75, kind = "frog", catchphrase= "Quatcha!")
sugarglider = PotentialRoomie("Henry III",5, cuteness_lvl= 90, kind= "Sugarglider", catchphrase= "Shweee")
juan = PotentialRoomie("Juan", 100, kind= "Horse", cuteness_lvl= 3, catchphrase="Who dares disturb my sleep.")
margot = PotentialRoomie("Margot", 89, kind= "Giraffe", cuteness_lvl= 60, catchphrase="I can't reach this, it's too low.")


print(sugarglider > juan)
print(sugarglider.fight(juan))
print(sugarglider.fight(froggo))
print(juan.fight(froggo))
print(juan.fight(sugarglider))
print(juan.fight(margot))
print(margot.fight(froggo))