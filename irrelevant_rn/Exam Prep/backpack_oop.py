class Backpack:
    def __init__(self, volume):
        self.volume = volume
        self.storage_left = volume
        self.items = []

    def pack(self,item):
        if not isinstance(item, Item):
            raise Warning("You can only pack items.")
        if self.volume < item.volume:
            raise AssertionError
        else:
            self.items.append(item)
            self.storage_left -= item.volume


    def current_volume(self):
        cv = 0
        for item in self.items:
            if isinstance(item, Item):
                cv += item.volume 
            else:
                raise Warning
        return cv
    
    def volume_left(self):
        return self.storage_left

    def unpack(self):
        item = self.items[-1]   
        self.items.remove(item)
        self.storage_left += item.volume
        if not self.items:
            return None
        return item

class Item:
    def __init__ (self, name, volume):
        self.name = name
        self.volume = volume
    
bp = Backpack(4.0)
print(bp.storage_left)
bp.pack(Item("water bottle", 0.75)) 
print(bp.current_volume())
bp.pack(Item("lighter", 0.05))
print(bp.current_volume())# 0.755
bp.unpack() # returns Item("lighter", 0.05) 
# bp.pack(Item("camping tent", 20.0)) # AssertionError!
print(bp.current_volume())
bp.pack(Item("Cat", 2.0))
print(bp.current_volume())

print(bp.unpack())