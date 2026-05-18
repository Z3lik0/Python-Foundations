#!/usr/bin/env python3

# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters.
def analyze(item):
    # Base case: if the input is a number (int or float)
    if isinstance(item, (int, float)):
        return (item, [item])

    # Base case: if the input is a string
    if isinstance(item, str):
        return (0, [len(item) * 3])

    # Base case: if the input is a dictionary
    if isinstance(item, dict):
        return (0, [item])

    # Base case: if the input is a list or tuple
    if isinstance(item, (list, tuple)):
        # Check if the list or tuple is empty
        if not item:
            return (0, [])

        # Use recursion to analyze each element in the list or tuple
        list_result = [analyze(element) for element in item]

        # Compute the sum of numbers in the list or tuple using recursion
        sum_result = sum([element[0] for element in list_result])

        return (sum_result, list_result)

    # Default case: return a tuple for other types
    return (0, [item])


if __name__ == "__main__":
    print(analyze("bob"))                      # just a string
    # (0, [9])
    print(analyze(3.5))                        # just a number
    # (3.5, [3.5])
    print(analyze({1: print}))                 # just an arbitrary value
    # (0, [{1: <built-in function print>}])
    print(analyze(["bob", "alice"]))           # list with just strings
    # (0, [9, 15])
    print(analyze([1, 3, 5]))                  # list with just numbers
    # (9, [1, 3, 5])
    print(analyze([1, [6.1, 1], 2.5, "s"]))    # mixed numbers, strings and nested lists
    # (10.6, [1, [6.1, 1], 2.5, 3])
    print(analyze([[["bob", 7], []], 3]))
    # (10, [[[9, 7], []], 3])
    # print(analyze([1, [{}, 2], print, "hi"]))  # mixed with other types
    # # (3, [1, [{}, 2], <built-in function print>, 6])
