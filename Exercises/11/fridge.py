class Fridge:
    def __init__(self):
        self.items = []

    def store(self, item):
        self.items.append(item)

    def take(self, item):
        try:
            self.items.remove(item)
            return item
        except ValueError:
            raise Warning("Item not found in the fridge.")

    def find(self, name):
        matching_items = [item for item in self.items if item[1] == name]
        if matching_items:
            return min(matching_items, key=lambda x: x[0])
        else:
            return None

    def take_before(self, date):
        expired_items = [item for item in self.items if item[0] < date]
        for item in expired_items:
            self.items.remove(item)
        return expired_items
    
    def __iter__(self):
        
        def take_second(elem):
            return elem[1]
        
        return iter(sorted(self.items, key=take_second))

    def __len__(self):
        return len(self.items)

# Example usage:
f = Fridge()
f.store((191127, "Butter"))
f.store((191117, "Milk"))

print("Items in the fridge:")
for item in f:
    print(f"- {item[1]} ({item[0]})")

expired_items = f.take_before(191120)
print("Expired items taken out:")
for item in expired_items:
    print(f"- {item[1]} ({item[0]})")

print("Items remaining in the fridge:")
for item in f:
    print(f"- {item[1]} ({item[0]})")

found_item = f.find("Milk")
if found_item:
    print(f"Found {found_item[1]} in the fridge with eat-by date {found_item[0]}")
else:
    print("Milk not found in the fridge")

taken_item = f.take((191127, "Butter"))
if taken_item:
    print(f"Took out {taken_item[1]} from the fridge with eat-by date {taken_item[0]}")

print("Items remaining in the fridge:")
for item in f:
    print(f"- {item[1]} ({item[0]})")
