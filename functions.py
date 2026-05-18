# class Data:
#     def __init__(self, obj_list:list):
#         self.data = obj_list
    
#     def compute(self, f1, f2):
#         return (f1(self.data), f2(self.data))



# objects = [1.7, 2.3, 3, 4]
# d = Data(objects)
# print( d.data is objects )
# print( d.compute(sum, min) )
# print( d.compute(min, max) )

def padded_zip(list_of_lists:list, padding = None):
    if not list_of_lists:
        return tuple()
    nb_of_lists = len(list_of_lists)
    max_len = 0
    res = []
    for x in range(nb_of_lists):
        if len(list_of_lists[x]) > max_len:
            max_len += len(list_of_lists[x])

    if not padding:
        for x in range(nb_of_lists):
            res.append(tuple(list_of_lists[x]))

    else:
        for x in range(nb_of_lists):
            pad_need = max_len - len(list_of_lists[x])
            the_padding = padding * pad_need
            if list_of_lists[x] != None:
                res.append(tuple(list_of_lists[x].append(the_padding)))

    return tuple(res)







l1 = [1, 2, 3, 4, 5]
l2 = [1.5, 2.5, 3.5, 4.5]
l3 = ["please", "send", "help"]
print(padded_zip([l1, l2, l3]))
print(padded_zip([l1, l2, l3, l1], "!"))
