def replace_thingie(string):
    string = string.replace("’","'")
    return string

string = '’hello’'
print(replace_thingie(string))


# def split(text):
#     if text == '':
#         return []
#     return(text.split(' '))

# # print(split('a bbb cc'))
# # print(split("my name is otto and my name's geoff and my name's awsten and we're all friends"))
# def rev_idx(some_list):
#     dictionary = {}
#     if some_list == []:
#         return dictionary
    
#     for i, n in enumerate(some_list):
#         n = n.lower()

#         if n not in dictionary:
#             dictionary[n] = [i]
#         else:
#             dictionary[n].append(i)
        
#     return sorted(dictionary.items())

# # print(rev_idx([]))
# # print(rev_idx(["a","b"]))
# # print(rev_idx(["a","B","A","aa"]))


# # assert rev_idx([]) == {}
# # assert rev_idx(["a","b"]) == {"a": [0], "b": [1]}
# # assert rev_idx(["a","B","A","aa"]) == {"a": [0, 2], "aa": [3], "b": [1]}

# def prod(x,y):
#     """positive x,y '*' isn't allowed."""
#     if x == 0 or y == 0:
#         return 0
#     res = 0
#     for n in range(1,x+1,1):
#         res += y
#     return res

# # print(
# # prod(2, 0),
# # prod(5, 2))

# #to make it recursive the function has to call itself

# def recursive(res, x, y):
#     if x == 0 or y == 0:
#         return 0
#     elif y == 1:
#         return res + x
#     else:
#         res += x
#         return recursive(res, x, y-1)

# print(recursive(res= 0, x=5, y=5))

# def recursive_product(x, y):
#     if y == 0:
#         return 0
#     elif y == 1:
#         return x
#     else:
#         print(x)
#         return x + recursive_product(x, y - 1)
    
# print(recursive_product(5,5))


# def reverse(l:list):
#     if l == []:
#         return []
#     elif len(l) == 1:
#         return 
#     else:
#         return l[-1::-1]

# # assert reverse([]) == []
# # assert reverse([2]) == [2]
# # assert reverse([2, 6, 5]) == [5, 6, 2]
# print(reverse([2, 6, 5]))