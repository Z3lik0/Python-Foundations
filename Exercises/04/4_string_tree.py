
# def stupid_tree(H):
#     string = ""
#     line = "1"

#     if H == 0:
#         return string

#     for number in range(2,H+2):
#         string += line + "\n"
#         prev_line = line
#         line = line + "*" + str(number)
        
#     for i in range(1,H,1):
#         count = i
#         index = prev_line.rfind("*")
#         prev_line = prev_line[:index]
#         string += prev_line + "\n"
        

#     return string[:-1]


# print(stupid_tree(20))


# # and ChatGPT says: 
# def build_string_pyramid(h):
#     s = ""  # Initialize an empty string
    
#     # First Half of the Pyramid
#     for i in range(1, h + 1):
#         line = '*'.join(str(j) for j in range(1, i + 1))
#         s += line + '\n'
    
#     # Second Half of the Pyramid
#     for i in range(h - 1, 0, -1):
#         line = '*'.join(str(j) for j in range(1, i + 1))
#         s += line + '\n'
    
#     return s

# # Test the function with height 5
# print(build_string_pyramid(5))

#!/usr/bin/env python3

# build a string 
def build_string_pyramid(h):
    num_lines = 2*h-1
    # One idea is to start with an empty string and append individual lines
    store = ['1']
    template = '1'
    for integer in range(2,h+1):
        current = integer
        template = f"{template}*{current} "
        store.append(template)

    for ele in store:
        print(ele)
    
    for i in store[-2::-1]:
        if i != None:
            print(i)

    
    # You may want to use nested loops and the range() function

    # Don't forget to return the result


# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
# See the console output and compare it to the image in the task description
print(build_string_pyramid(4))



