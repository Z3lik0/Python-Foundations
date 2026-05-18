#make sure to master the counter module.. it could come in handy!
from collections import Counter

def biggest_dict_key(dictionary):
    max_value = 0
    max_key = None
    for key, value in dictionary.items():
        if value > max_value:
            max_value = value
            max_key = key
    return max_key

def are_all_elements_same(lst):
    return len(set(lst)) == 1

# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!
def min_domino_rotations(top, bottom):
    num_of_dominoes = len(top)
    target_nums = [0, 1, 2, 3, 4, 5, 6]
    counter_top = Counter(top)
    counter_bottom = Counter(bottom)

    if are_all_elements_same(top) or are_all_elements_same(bottom):
        return 0

    max_key = biggest_dict_key(counter_top + counter_bottom)

    if counter_top[max_key] + counter_bottom[max_key] >= num_of_dominoes:
        flips = num_of_dominoes - max(counter_top[max_key], counter_bottom[max_key])
    else:
        flips = -1

    return flips

# Testing the function
print(min_domino_rotations([2, 6, 2, 1, 2, 2], [5, 2, 4, 2, 3, 2]))
print(min_domino_rotations([3, 5, 1, 2, 6], [3, 6, 3, 3, 6]))




# The following line calls the function which will print # value to the Console.
# This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!


