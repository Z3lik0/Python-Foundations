#!/usr/bin/env python3

# use this list of presumably known Whatsapp numbers to check
# whether a trial nr from the function below exists in Whatsapp.
# Note that the grading framework might use different numbers here.
wa_nrs = ["0781111119", "0792653913", "0797763139", "0792793193", "0781139022", "0764320165"]


# This signature is required for the automated grading to work. 
# Do not rename the function or change its list of parameters.
def get_possible_nrs(n):
    length = len(n)
    first_two = n[:2]
    
    if length != 9 or first_two != '07': #validity check for #digits and 07 as beginning
        raise UserWarning("The function only works when the input is 9 digits long silly")
    
    possible_nrs_for_juliet = set()
    for position in range(9):
        for digit in range(10):
            combination = '07' + n[2:2+position] + str(digit) + n[2+position:] 
            possible_nrs_for_juliet.add(combination)
            candidates = list(possible_nrs_for_juliet)
            Juliette = [x for x in candidates if x in wa_nrs]
    return Juliette


    # and should return a list of all whatsapp numbers that might belong to juliet 

    # Don't forget to return your result

# For this particular number, the function should find the
# last element in wa_nrs
#print(get_possible_nrs("076432165"))
num_list = get_possible_nrs("076432165")
print(num_list)