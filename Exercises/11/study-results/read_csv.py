#!/usr/bin/env python3

import os

# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!
def get_average_grade(path):
    # Sidenote: make sure you always refer to 'path' inside this
    # function, and not to a specific path string directly. Your
    # implementation may be called with different paths.
    if not os.path.exists(path):
        return None # what to do?
    
    with open(path, 'r') as gradesfile:
        grades_list = [line.strip() for line in gradesfile.readlines()]
    
    grades = []
    for line in grades_list:
        if ':' in line and line and not line[0] == '#':
            i = line.find(':')
            # subject = line[:i]
            if len(line) > i+1:
                grades.append(float(line[i+1:]))
            else: 
                continue
    try:    
        total = sum(grades)
        n_subs = len(grades)
        average = total / n_subs
    except:
        return 0.0
    
    return average


# The following line calls the function and prints the return
# value to the console. This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!

INPUT_PATH = "/Users/alina/Desktop/Inf1/Exercises/11/study-results/task/my_gradwetr"
print(get_average_grade(INPUT_PATH))
