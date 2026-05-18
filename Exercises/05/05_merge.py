#!/usr/bin/env python3

# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!

def merge(a, b):
    merged = []

    if a == [] or b == []:
        return merged

    for i in range(max(len(a),len(b))):
        try: 
            x, y = a[i], b[i]
            
        except IndexError:
            if i >= len(a) and i < len(b):
                x, y= a[-1], b[i]
                
            elif i >= len(b) and i < len(a):
                x, y = a[i],b[-1]

            elif i >= len(a) and i  >= len(b):
                x, y = a[-1],b[-1]

        merged.append((x,y))

    return merged



# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!

t1 = merge([0, 1, 2], [5, 6, 7]) # should return [(0, 5), (1, 6), (2, 7)]
t2 = merge([2, 1, 0], [5, 6])    # should return [(2, 5), (1, 6), (0, 6)]
t3 = merge([], [2, 3])           # should return []
t4 = merge([0, 1, 2], [5, 6])

print(t2)