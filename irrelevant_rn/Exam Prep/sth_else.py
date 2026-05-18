# def hailstone(n:int):
#     elements = [n]
#     if n % 2 == 0:
#         n = n/2
#     else: 
#         n = n*3 + 1

#     while n != 1:
#         if n % 2 == 0:
#             elements.append(int(n))
#             n = n / 2
#         else:
#             elements.append(int(n))
#             n = n * 3 + 1
#     elements.append(int(n))
#     return elements
        
# print(hailstone(1))


#recursion
class Node:
    def __init__(self, v, l=None, r=None):
            self.v = v
            self.l = l
            self.r = r

root = Node(10, \
    Node(5, Node(3), Node(18)), \
    Node(15, Node(8)))

def range_sum(node, lower, upper):
    if node == None:
        return 0 
         
    if node.v < lower:
         return range_sum(node.l, lower, upper) + range_sum(node.r, lower, upper)
    elif node.v >= upper:
         return range_sum(node.l, lower, upper) + range_sum(node.r, lower, upper)
    
    return node.v + range_sum(node.l, lower, upper) + range_sum(node.r, lower, upper)

# print(range_sum(root, 9, 11))

# assert range_sum(Node(7), 1, 100) == 7
# assert range_sum(Node(2, Node(3, Node(4))), 2, 4) == 5 
# assert range_sum(root, 4, 10) == 13 # see example above


def build_string_pyramid(h):
    s = ''
    for i in range(1, h + 1):
        line = '*'.join(str(x) for x in range(1, i + 1))
        s += line + '\n'

    for i in range(h - 1, 0, -1):
        line = '*'.join(str(x) for x in range(1, i))
        s += line + '\n'

    return s


def build_string_pyramid(h):
    if h == 0:
         return ""
    if h == 1:
         return "1"
    
    s = "1"
    pyramid_list = []
    first_half = []
    second_half = []

    for n in range(2, h+2):
        first_half.append(s)
        addition = f"*{n}"
        s += addition
    pyramid_list.extend(first_half)

    second_half = first_half[h-2::-1]
    pyramid_list.extend(second_half)

    s = '\n'.join(pyramid_list)

    return s

# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
# See the console output and compare it to the image in the task description
# print(build_string_pyramid(15))

#!/usr/bin/env python3
import random

# These variables are required for the automatic grading to work, do not change
# their names. You can change values of these variables.
min_length_global = 0
max_length_global = 5
char_start_global = 30
char_end_global = 65


# This signature is required for the automated grading to work.
# You must not rename the function or change its list of parameters.
def fuzzer(min_length, max_length, char_start, char_end):
    s = ''
    for char in range(random.randint(min_length, max_length+1)):
        c = chr(random.randint(char_start, char_end))
        s += c
    return s

# def fuzzer(min_length, max_length, char_start, char_end):
#     s = ''.join([chr(random.randint(char_start,char_end+1)) for _ in range(random.randint(min_length, max_length+1))])
#     return s


# This signature is required for the automated grading to work.
# You must not rename the function or change its list of parameters.
def calculate_factorial(inp):
    if isinstance(inp, str):
        try:
            int(inp)
        except TypeError:
            return TypeError("TypeError: string")
    elif inp < 0:
        raise ValueError("ValueError: number negative")
    elif inp > 10:
        raise ValueError("ValueError: number too large")
    elif inp == 0:
        return 1
    
    else:
        factorial = 1
        for f in range(inp, 1, -1):
            factorial *= f

    return factorial


# This signature is required for the automated grading to work.
# You must not rename the function or change its list of parameters.
def run(trials):
    summary = []
    for n in range(trials):
        try:
            x =calculate_factorial(fuzzer(min_length_global,max_length_global,char_start_global,char_end_global))
        except TypeError as e:
            summary.append((1,str(e)))
        except ValueError as e:
            if "ValueError: number negative" in str(e):
                summary.append((1, str("ValueError: number negative")))
            if "ValueError: number too large" in str(e):
                summary.append((1, str("ValueError: number too large")))
        except:
            summary.append((1,"Other error"))
        else: 
            summary.append((0,''))
    return summary

# The following line calls the function run and prints the return
# value to the Console.
print(run(10))
# x = fuzzer(5, 10, 43, 57)
# print(x)
# print('length:',len(str(x)))
# print('factorial:', calculate_factorial(1))
# print("""The function run has one input parameter trials (an integer) and 
#       returns a list of tuples, containing feedback on executing the calculate_factorial function with random inputs. 
#       The function run should run your function calculate_factorial as many times as specified in trials. 
#       Each time calculate_factorial is run, it should be provided with a new random input obtained by calling the fuzzer function. 
#       For the parameter input for the function fuzzer use the provided global variables instead of passing values directly to the function. 
#       For each run, a new tuple should be appended to the return value, where each tuple consists of two elements. 
#       The first element is an integer which can be 0 (success) or 1 (failure) and the second element contains a string. 
#       When calculate_factorial throws a ValueError, the error should be caught and a tuple with the elements 1 and the error message should be added to the list which will be returned. 
#       For example if calculate_factorial raises an ValueError with the message "ValueError: number too large", the following tuple should be added to the list: (1, "ValueError: number too large"). 
#       Any other thrown error should be caught and a tuple with the elements 1 and the string "Other error" should be added to the list. If no error is thrown, a tuple with the elements 0 and an empty string should be added to the list. 
#       If no element is added to the resulting list, an empty list should be returned.
# """)