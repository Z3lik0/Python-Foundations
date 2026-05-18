#!/usr/bin/env python3

class Inventory:
    def __init__(self, player_name:str = "DEFAULT", inv_balance:int = 0, max_weight = 0):
        self.__player_name = player_name
        self.__balance = inv_balance #impacted by sales and purchases
        self.__max_weight = max_weight 
        self.__inv = [] #each item: (item_name, item_value, item_weight).
        
    def collect(self, item):
        self.__proper_item(item)

        delta_weight =  self.__max_weight - self.get_inv_weight()
        item_weight = item[2]
        if delta_weight > item_weight:
            self.__inv.append(item)
        else:
            raise Warning("ehm no, clearly this item is *too heavy* for you.")
    
    def get_inv_weight(self):
        inv_weight = 0
        for item in self.__inv:
            inv_weight += item[2]
        return inv_weight
  
    def get_balance(self):
        return self.__balance

    def get_inv_value(self):
        inv_val = 0
        for item in self.__inv:
            inv_val += item[1]
        return inv_val
        
    def drop(self, item):
        self.__proper_item(item)

        if item in self.__inv:
            self.__inv.remove(item)
        else:
            raise Warning("Hey. You own no such item.")

    def sell(self, item): #impacts balance
        self.__proper_item(item)

        if item in self.__inv:
            self.__balance += item[1]
            self.__inv.remove(item)
        
    def buy(self, item):
        self.__proper_item(item)

        if self.__balance >= item[1]:
            self.__balance -= item[1]
            self.__inv.append(item)
        else: 
            raise Warning("You're lacking the necessary lana rn.")

#implement this function to check if a given object fits the described type for an item (3-tuple of string, int, int)
#raise a Warning if it doesn't
    def __proper_item(self, item):
        if not isinstance(item, tuple):
            raise Warning("This is not even a tuple. Try again")
        elif len(item) != 3:
            raise Warning("The format is supposed to be: item_name, item_value, item_weight")
        elif not isinstance(item[0], str):
            raise Warning("Item name has to be a string.")
        elif not isinstance(item[1], int):
            raise Warning("Item value has to be an integer!")
        elif not isinstance(item[2], int):
            raise Warning("Item weight has to be an integer!")

    def __iter__(self):
        return iter(sorted(self.__content, key=lambda item: item[1], reverse=True))

    def __len__(self):
        return len(self.__inv)
