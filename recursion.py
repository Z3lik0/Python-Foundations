# class StringDict(dict):
#     def __init__(self,_mydict=None):
#         if not _mydict:
#             self._mydict = {}
            
#         else:
#             self._mydict = _mydict

#     def __str__(self):
#         return f'{self._mydict}'

#     def __setitem__(self, key, item):
#         self.__dict__[key] = str(item)

#     def __getitem__(self, key):
#         return self.__dict__[key]

#     def __repr__(self):
#         return repr(self.__dict__)

#     def __len__(self):
#         return len(self.__dict__)

#     def __delitem__(self, key):
#         del self.__dict__[key]

#     def clear(self):
#         return self.__dict__.clear()

#     def copy(self):
#         return self.__dict__.copy()

#     def has_key(self, k):
#         return k in self.__dict__

#     def update(self, *args, **kwargs):
#         return self.__dict__.update(*args, **kwargs)

#     def keys(self):
#         return self.__dict__.keys()

#     def values(self):
#         return self.__dict__.values()

#     def items(self):
#         return self.__dict__.items()

#     def pop(self, *args):
#         return self.__dict__.pop(*args)

#     def __cmp__(self, dict_):
#         return self.__cmp__(self.__dict__, dict_)

#     def __contains__(self, item):
#         return item in self.__dict__

#     def __iter__(self):
#         return iter(self.__dict__)

# d1 = StringDict()
# print(d1)
# d1[1] = 100
# d1["abc"] = print
# print(d1)
# print(isinstance(d1[1], str))
# print(1 in d1)
# print(100 in d1)
# print(len(d1))
# d2 = StringDict({"abc": print, 1: "100"})
# d3 = StringDict({"abc": max})
# print(d1 == d2)
# print(d1 == d3)

class BinaryTree:
    def __init__(self, key, value = 0, left = None, right = None):
        self.key = key
        self.v = value
        self.l = left
        self.r = right

    def tally(self, needle):
        if not self.l and not self.r:
            return 0 
            
        elif self.key == needle:
            return self.v + self.tally(self.l) + self.tally(self.r)
       
        else:
            return  self.tally(self.l) + self.tally(self.r)

tree = BinaryTree("root",
    left = BinaryTree("A",
        left = BinaryTree("B", 20,
            left = BinaryTree("C", 60),
            right = BinaryTree("D", -50)
        ),
        right = BinaryTree("E",
            right = BinaryTree("D", 70)
        )
    ),
    right = BinaryTree("D", 80)
)
print(tree.tally("C"))  # - 0 - 0 - 20 + 60 - -50 - 0 - 70 - 80
print(tree.tally("D"))  # - 0 - 0 - 20 - 60 + -50 - 0 + 70 + 80