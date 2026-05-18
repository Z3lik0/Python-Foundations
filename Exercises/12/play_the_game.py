from private_inventory_class import Inventory

butter_knife = ("butter knife", 2, 1)
mighty_sword = ("mighty sword", 500, 25)
duckie = ("duckie", 30, 5)
some_trash = ("trash", 0, 40)
flower = ('flower', 2, 2)
########################################################
asu_inv = Inventory("Asu", max_weight= 500)
asu_inv.collect(butter_knife)

print(f"Value: {asu_inv.get_inv_value()}, Weight: {asu_inv.get_inv_weight()}")

asu_inv.collect(mighty_sword)
asu_inv.collect(some_trash)

print(f"Value: {asu_inv.get_inv_value()}, Weight: {asu_inv.get_inv_weight()}")

asu_inv.drop(some_trash)

print(f"Value: {asu_inv.get_inv_value()}, Weight: {asu_inv.get_inv_weight()}")

asu_inv.sell(butter_knife)


print(asu_inv.get_balance())
asu_inv.buy(flower)
print(asu_inv.get_balance())

inv = Inventory("Great player name",  max_weight=300)
inv.collect(butter_knife)
inv.collect(mighty_sword)
inv.collect(duckie)
inv.sell(butter_knife)

# print(inv.get_balance())
# print(inv.get_inv_weight())