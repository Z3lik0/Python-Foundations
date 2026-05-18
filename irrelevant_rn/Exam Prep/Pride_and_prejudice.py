#write a function initializing a dictionary from a list of characters
# def create_dict_from_list(data):
#     tionary = {}
#     for item in data:
#         if 'Mr.' in item:
#             tionary[item] = "male character"
#         elif 'Mrs.' in item or 'Miss' in item:
#             tionary[item] = "female character"
#         else:
#             tionary[item] = "character"
#     return tionary

# #write a function initializing a dictionary from a list of characters
# def create_dict_from_list(data):
#     dictionary = {}
#     for character in data:
#         dictionary[character[0]] = []
#         for item in character:
#             if item != character[0]:
#                 dictionary[character[0]].append(item)
            
#     return dictionary

# def create_list_from_dict(data:dict):
#     keys_list = []
#     keys_list.extend(data.keys())
#     values_list = []
#     values_list.extend(data.values())
#     return keys_list,values_list 


# character_list = ['Elizabeth', 'Darcy', 'Jane', 'Mr. Bingley', 'Mr. Bennet', 'Mrs. Bennet', 'Lydia', 'Mr. Collins', 'Charlotte', 'Lady Catherine de Bourgh', 'Mr. Wickham', 'Georgiana', 'Miss Bingley']
# print(create_dict_from_list(character_list))
# print(create_dict_from_list([]))

# character_attributes = [['Elizabeth', 'protagonist', 'second oldest Bennet sister', 'Flaw: not recognizing her own bias'], ['Darcy', 'protagonist','Flaw: being unsociable'], ['Jane', 'oldest Bennet sister', 'Flaw: too naive'], ['Mr. Bingley', "Jane's love interest"]]
# print(create_dict_from_list(character_attributes))

# pnp_dict = (create_dict_from_list(character_list))
# print(create_list_from_dict(pnp_dict))
import datetime
from abc import ABC, abstractmethod

class Book(ABC):
    def __init__(self,name):
        self.name = name

    @abstractmethod
    def hobby():
        pass
        

class PnPCharacter(Book):
    """This stores some attributes for each Pride and Prejudice Character added"""
    def __init__ (self, full_name, birthyear, hobbies):
        self.full_name = full_name
        self.birthyear = birthyear #yyyy
        self.hobbies = hobbies

        self.first_name = self.full_name.split(' ')[0]
        self.last_name = self.full_name.split(' ')[-1]

    def hyp_age_today(self, current_year):
        year = current_year
        age = year - self.birthyear
        return f"This character was born {age} years ago!"
    
    def hobby(self):
        state = f"They sure loved {self.hobbies}!"
        return state


main_chara = PnPCharacter('Elizabeth Bennet', 1774, 'reading')
print(main_chara.hyp_age_today(2023))
main_chara2 = PnPCharacter('Fitzwilliam Darcy', 1767, 'reading')
print(main_chara2.hobby())
