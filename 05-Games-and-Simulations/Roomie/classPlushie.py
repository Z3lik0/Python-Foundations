from Roomie.inheritance import Roomie

class Plushie(Roomie):
    def __init__(self, name, power_lvl, appearance:str, strengths:list, weaknesses:list):
        self.name = name
        self.power_lvl = power_lvl
        self.appearance = appearance
        self.strengths = strengths
        self.weaknesses = weaknesses

    def __eq__(self, other):
        if not isinstance(other, Plushie):
            return NotImplemented
        if len(self.strengths) == len(other.strengths) and len(self.weaknesses) == len(other.weaknesses):
            return True
        else: 
            False

    def __gt__ (self, other):
        if not isinstance(other, Plushie):
            raise Warning("Well this is exclusive to Plushie Wars.")
        elif len(self.strengths) > len(other.strengths) and len(self.weaknesses) < len(other.weaknesses):
            return True
        elif len(self.strengths) > len(other.strengths) and len(self.weaknesses) > len(other.weaknesses):
            return "Tricky, {self.name} has more strengths but also more weaknesses."
        elif len(self.strengths) < len(other.strengths) and len(self.weaknesses) < len(other.weaknesses):
            return "Tricky, {self.name} has fewer weaknesses but also fewer strengths."
        else:
            return False

    def __lt__ (self, other):
        if not isinstance(other, Plushie):
            raise Warning("Well this is exclusive to Plushie Wars.")
        elif len(self.strengths) < len(other.strengths) and len(self.weaknesses) > len(other.weaknesses):
            return True
        elif len(self.strengths) < len(other.strengths) and len(self.weaknesses) < len(other.weaknesses):
            return "Tricky, {self.name} has fewer strengths but also fewer weaknesses."
        elif len(self.strengths) > len(other.strengths) and len(self.weaknesses) > len(other.weaknesses):
            return "Tricky, {self.name} has more strengths but also more weaknesses."
        else:
            return False
    
    def fight(self, other):
        if not isinstance(other, Plushie):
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


froggo = PotentialRoomie(name = "Froggo", power_lvl= 20, cuteness_lvl= 75, kind = "frog", catchphrase= "Quatcha!")
sugarglider = PotentialRoomie("Henry III",5, 90, "Sugarglider", "Shweee")
juan = PotentialRoomie("Juan", 100,"Horse", 3, "Who dares disturb my sleep.")
