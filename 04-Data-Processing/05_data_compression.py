#!/usr/bin/env python3

# This signature is required for the automated grading to work. 
# Do not rename the function or change its list of parameters.


#[x for x in sorted(data.keys())]
def compress(data): #a dictionary:
    if data == []:
        return (tuple(), [])
    elif data == [{}]:
        return (tuple(),[tuple()])
   
    temp_keys = [x for x in sorted(data[0].keys())]
    
    tpl = tuple(temp_keys)

    tpl_values = []
    for dictionary in data:
        temp_values = [dictionary[key] for key in tpl]
        tpl_values.append(tuple(temp_values))


    return tpl, tpl_values

# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!
data = [
    {"a": 1, "b": 2, "c": 3},
    {"a": 4, "c": 6, "b": 5}
]
print(compress(data))


# def compress(data): #a dictionary:
#     keys_list = []
#     for d in data:
#         keys_list.extend((sorted(d.keys())))
#     return keys_list

#[x for x in sorted(data.keys())]
# def compress(data): #a dictionary:
#     if data == []:
#         return tuple([],tuple())
#     elif data == {}:
#         return tuple(tuple(),[tuple()])
    
#     all_keys = [] 
#     for d in data:
#         if type(d) == dict:
            
#             temp_keys = []
#             temp_keys.extend(sorted(d.keys()))
#             tpl = tuple(temp_keys)
#             all_keys.append(tpl)
 
#     return all_keys
