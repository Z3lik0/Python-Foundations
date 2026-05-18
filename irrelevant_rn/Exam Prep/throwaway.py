







def create_grid(dimensions, length):
    
    row = [0 for x in range(length)]
    board = [row for x in range(dimensions)]
    return board

print(create_grid(3,3))
board1 = create_grid(3,3)

board1[1]
print(board1[1])
print(board1[1][1]
)
board1[0][1] = 1

print(board1)




# #!/usr/bin/env python3
# from unittest import TestCase
# import numpy 




# class MagicDrawingBoard:
#     def __init__(self, length, dimensions):
#         self.dimensions, self.length = dimensions, length 
#         # self.board = numpy.zeros((dimensions,length), dtype=int)
#         row = [0 for x in range(length)]
#         board = [row for y in range(dimensions)]
#         self.board = board

#     def pixel(self, coordinate):
#         x, y = coordinate
#         try:
#             self.board[y][x] = 1
#         except IndexError:
#             print('there has been some exception.')
#         return self.board
    
#     def rect(self, upper, lower):
#         ux, uy = upper
#         lx, ly = lower

#         if ux > lx or uy > ly:
#             raise Warning("The shape is out of bounds.")
#         else: 
#             for x in range(ux, lx+1):
#                 for y in range(uy, ly+1):
#                     self.pixel((x,y))
        
#         return self.board


#     def img(self):
#         rows = [''.join(map(str,row))for row in self.board]
#         board = '\n'.join(board) 
#         return board


#     def reset(self):
#         self.board = numpy.zeros((self.dimensions, self.length), dtype=int)

# db = MagicDrawingBoard(6,4) # instantiation of a specific size
# db.pixel((1,1)) # draw at one coordinate
# # db.rect((2,2), (5,4)) # draw a rectangle
# img = db.img() # return the drawn image
# print(img)
# # db.reset() # reset the field again

# # de = MagicDrawingBoard(6,4)
# # de.reset()
# # de.rect((0,0), (3,3))
# # print(de.board)
# # de.reset()
# # de.pixel((0,0))
# # print(de.board)



# # db = MagicDrawingBoard(6,4) # instantiation of a specific size
# # db.pixel((1,1)) # draw at one coordinate
# # db.rect((2,2), (5,4)) # draw a rectangle
# # img = db.img() # return the drawn image
# # #db.reset() # reset the field again

# # print(img)

# # db = MagicDrawingBoard(6, 4)
# # #db.pixel((1, 1))
# # db.rect((2, 2), (5, 4))
# # string_questionmark = numpy.array2string(db.board, separator='')
# # print(((string_questionmark[1:-1])))
# # class PublicTestSuite(TestCase):

#     # def test_example(self):
#         # db = MagicDrawingBoard(6, 4)
#         # db.pixel((1, 1))
#         # db.rect((2, 2), (5, 4))
#         # actual = db.img()
#         # expected = "\n".join(["000000",
#         #                       "010000",
#         #                       "001110",
#         #                       "001110"])
#         # self.assertEqual(expected, actual)











# # text = "Python is a powerful programming language."
# # result = len(text.split()) > 5 and text[0].isupper() and text.endswith(".")
# # print(result)

# # birthyears = [('Luna', 3), ('Alina', 2001),('Fernando', 1994),('Pascal', 1998), ('Flurina', 2003)]
# # peeps_after_2000 = [tuple[0] for tuple in birthyears if tuple[1]  > 1999]
# # peeps_pre_2000 = [tuple[0] for tuple in birthyears if tuple[1]  < 2000]
# # print(f"people born before 2000: {peeps_pre_2000} & people born after 2000: {peeps_after_2000}")

# # #better approach:
# # older_than_20 = [(name, year) for name, year in birthyears if year > 19]
# # younger_than_20 = [name for name, year in birthyears if year < 20]

# # # # # # testing my understanding in strings, concatinating and sliceing
# # print (older_than_20)
# # # # # reverse the following string!
# # # # secret_message = "!hcum os uoy evol tsuj I ,ulF"
# # # # sol1 = secret_message[-1::-1]
# # # # print(sol1)
# # # # # skip every 3rd character:

# # # # skip_third = '<3<<3<<3<<3<<3<<3<<3<<3'
# # # # new_string = ''
# # # # for i, n in enumerate(skip_third,1):
# # # #     if i % 3 =
# # = 0:
# # # #         continue
# # # #     else: 
# # # #         new_string += n
# # # # print(new_string)
        

# # # # make those be hearts:
# # # make_hearts_only = 'lwerja<<3<<3<<3<<3<<3<<3<<3<<3'
# # # hearts = ''
# # # print(hearts)
# # # for n in (make_hearts_only):
# # #     if hearts == '' or hearts[-1]!= '<':
# # #         if n == '<':
# # #             hearts += n
# # #     elif n == '3' and hearts[-1] != '3':
# # #         hearts += n
        
# # #     else:
# # #         continue
# # # print(hearts)
    
# # # #isolate the word "bubbles"
# # # anti_anger = " Well i'm just so fucking pissed at you right now bubbly bubbles."
# # # print(anti_anger[anti_anger.find('bubbles'):anti_anger.find('bubbles')+len('bubbles')])

# # # #that's confusing.. let's try again. 
# # # start_index = anti_anger.find('bubbles')
# # # bubbles_len = len('bubbles')
# # # end = start_index + bubbles_len
# # # isolated = anti_anger[start_index:end]
# # # print(isolated)

# # # #concatinate using f strings and + sign and make this hater's comment a wholesome thing.
# # # hater1 = "You’re an idiot! I hope you learnt a valuable lesson."

# # dict = ({1: 'D', 2: 'B', 3: 'B', 4: 'E', 5: 'A'})

# # sorted_keys = sorted(dict) # [1, 2, 3, 4, 5]

# # dict_vals = []
# # dict_vals.extend(dict.values())
# # sorted_vals = sorted(dict_vals)
# # print(sorted(dict_vals))

# # ehrr = list(zip(sorted_keys,sorted_vals))
# # print(ehrr)

# # for tupple in ehrr:
# #     print(f"Well if we go by rank then {tupple[0]} and {tupple[1]} are a great pair!")






























# # # # # testing my understanding in strings, concatinating and sliceing

# # # # # reverse the following string!
# # # # secret_message = "!hcum os uoy evol tsuj I ,ulF"
# # # # sol1 = secret_message[-1::-1]
# # # # print(sol1)
# # # # # skip every 3rd character:

# # # # skip_third = '<3<<3<<3<<3<<3<<3<<3<<3'
# # # # new_string = ''
# # # # for i, n in enumerate(skip_third,1):
# # # #     if i % 3 =
# # = 0:
# # # #         continue
# # # #     else: 
# # # #         new_string += n
# # # # print(new_string)
        

# # # # make those be hearts:
# # # make_hearts_only = 'lwerja<<3<<3<<3<<3<<3<<3<<3<<3'
# # # hearts = ''
# # # print(hearts)
# # # for n in (make_hearts_only):
# # #     if hearts == '' or hearts[-1]!= '<':
# # #         if n == '<':
# # #             hearts += n
# # #     elif n == '3' and hearts[-1] != '3':
# # #         hearts += n
        
# # #     else:
# # #         continue
# # # print(hearts)
    
# # # #isolate the word "bubbles"
# # # anti_anger = " Well i'm just so fucking pissed at you right now bubbly bubbles."
# # # print(anti_anger[anti_anger.find('bubbles'):anti_anger.find('bubbles')+len('bubbles')])

# # # #that's confusing.. let's try again. 
# # # start_index = anti_anger.find('bubbles')
# # # bubbles_len = len('bubbles')
# # # end = start_index + bubbles_len
# # # isolated = anti_anger[start_index:end]
# # # print(isolated)

# # # #concatinate using f strings and + sign and make this hater's comment a wholesome thing.
# # # hater1 = "You’re an idiot! I hope you learnt a valuable lesson."

# # dict = ({1: 'D', 2: 'B', 3: 'B', 4: 'E', 5: 'A'})

# # sorted_keys = sorted(dict) # [1, 2, 3, 4, 5]

# # dict_vals = []
# # dict_vals.extend(dict.values())
# # sorted_vals = sorted(dict_vals)
# # print(sorted(dict_vals))

# # ehrr = list(zip(sorted_keys,sorted_vals))
# # print(ehrr)

# # for tupple in ehrr:
# #     print(f"Well if we go by rank then {tupple[0]} and {tupple[1]} are a great pair!")