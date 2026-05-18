#!/usr/bin/python3

# Implement the following three functions according to the specification.

def add_stock(warehouse, product):
    if product in warehouse:
        warehouse[product] += 1
    else: 
        warehouse[product] = 1
    pass

def remove_stock(warehouse, product):
    if product in warehouse and warehouse[product]!= 1:
        warehouse[product] -= 1
    elif product in warehouse and warehouse[product]== 1:
        del warehouse[product]
    else: 
        print(f"{product} not in stock")
    pass

def get_stock(warehouse, product):
    if product in warehouse:
        print(warehouse[product])
    else: 
        print(f"{product} not in stock")
        return 0
        


# The following code is just here as an example for you to try your
# implementation. Uncomment it and run it if you want. Feel free to modify it.
# However, make sure it doesn't break your solution when submitting.

#warehouse = { "A": 10, "B": 15, "C": 1, "D": 2 }
#add_stock(warehouse, "A")    # stock for A should now be 11
#remove_stock(warehouse, "D") # stock for D should now be 1
#remove_stock(warehouse, "C") # The key/value pair for key "C" should be removed
#remove_stock(warehouse, "X") # should print: X not in stock
#get_stock(warehouse, "B")    # should return 15
#get_stock(warehouse, "C")    # should return 0
#print(warehouse)             # to see if it worked

warehouse1 = { "Y-Box Gaming Console": 14,
  "Somsong Flatscreen TV": 11,
  "Logotech Mouse": 251,
  'Dill 13" Laptop': 41,
  "oPhone 15": 881,
  "Nokla 3210": 2
}

def add_stock(warehouse,product):
    if product in warehouse:
        warehouse[product] += 1 

    else: 
        warehouse[product] = 1

def remove_stock(warehouse, product):
    if product not in warehouse:
        print(f"{product} not in stock" )
    elif warehouse[product] == 1:
        del(warehouse[product])
    else:
        warehouse[product] -= 1

def get_stock(warehouse, product):
    if product not in warehouse:
        return 0
    return warehouse[product]
        

warehouse = { "A": 10, "B": 15, "C": 1, "D": 2 }
add_stock(warehouse, "A")    # stock for A should now be 11
remove_stock(warehouse, "D") # stock for D should now be 1
remove_stock(warehouse, "C") # The key/value pair for key "C" should be removed
remove_stock(warehouse, "X") # should print: X not in stock
get_stock(warehouse, "B") # should return 15
print(get_stock(warehouse, "C"))

   # should return 0
print(warehouse)             # to see if it worked

