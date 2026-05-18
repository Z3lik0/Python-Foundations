#stuff im my room and 
from abc import ABC, abstractmethod

class Roomie(ABC):

    @abstractmethod
    def __eq__(self, other):
        pass

    @abstractmethod
    def __gt__(self, other):
        pass

    @abstractmethod
    def __lt__(self, other):
        pass

    @abstractmethod
    def fight(self, other):
        return self > other

   





class Pet(Roomie): 
    pass

class Decor(Roomie):
    pass
