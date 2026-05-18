#!/usr/bin/env python3

# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters.
def analyze(item):
    if not item: 
        return (0,item)
    
    if isinstance(item, list):
        current = item[0]

        if len(item) == 1:
            if isinstance(current, int):
                return (current, [current])
            else: 
                return (0, [current])
            
        # for floats and integers
        elif isinstance(current, int) or isinstance(current, float):
            sum_result, list_result = analyze(item[1:])
            return (current + sum_result, [current] + list_result)
        # for strings no summation (len(str)*3)
        elif isinstance(current, str):
            return (0 + analyze(item[1:]), [len(current)*3])
        # for dict (no summation, no change)
        elif isinstance(current, dict):
            return (0  + analyze(item[1:]), [current])
    
        return (current  + analyze(item[1:]), [current])
    
    else: 
        return item


# The following line calls the function and prints the return
# value to the Console only, if this file is run as the main file.
# This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!
if __name__ == "__main__": # Do not change this line, it could affect the grading
    item = [1, [6, 1, {}], 2, "s"]
    print(analyze(item))



# print(analyze("bob"))                      # just a string
# # (0, [9])
# print(analyze(3.5))                        # just a number
# # (3.5, [3.5])
# print(analyze({1: print}))                 # just an arbitrary value
# # (0, [{1: <built-in function print>}])
# print(analyze(["bob", "alice"]))           # list with just strings
# # (0, [9, 15])
# print(analyze([1, 3, 5]))                  # list with just numbers
# # (9, [1, 3, 5])
# print(analyze([1, [6.1, 1], 2.5, "s"]))    # mixed numbers, strings and nested lists
# # (10.6, [1, [6.1, 1], 2.5, 3])
# print(analyze([[["bob", 7], []], 3]))
# # (10, [[[9, 7], []], 3])
# print(analyze([1, [{}, 2], print, "hi"]))  # mixed with other types
# # (3, [1, [{}, 2], <built-in function print>, 6])