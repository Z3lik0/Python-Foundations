#!/usr/bin/env python3
from unittest import TestCase
import numpy 

class MagicDrawingBoard:
    def __init__(self, length, dimensions):
        self.dimensions, self.length = dimensions, length 
        self.board = numpy.zeros((dimensions,length), dtype=int)
            
    def pixel(self, coordinate):
        try:
            self.board[(coordinate)] = 1
        except IndexError:
            print('there has been some exception.')
        return self.board
    
    def rect(self, upper, lower):
        ux, uy = upper
        lx, ly = lower

        if ux > lx or uy > ly:
            raise Warning("The shape is out of bounds.")
        else: 
            for x in range(ux, lx+1):
                for y in range(uy, ly+1):
                    self.pixel((x,y))
        
        return self.board


    def img(self):
        rows = [''.join(map(str,row))for row in self.board]
        '\n'.join(rows) 
        return '\n'.join(rows) 


    def reset(self):
        self.board = numpy.zeros((self.dimensions, self.length), dtype=int)

db = MagicDrawingBoard(6,4) # instantiation of a specific size
db.pixel((1,1)) # draw at one coordinate
db.rect((2,2), (5,4)) # draw a rectangle
img = db.img() # return the drawn image
print(img)
# db.reset() # reset the field again

# de = MagicDrawingBoard(6,4)
# de.reset()
# de.rect((0,0), (3,3))
# print(de.board)
# de.reset()
# de.pixel((0,0))
# print(de.board)



# db = MagicDrawingBoard(6,4) # instantiation of a specific size
# db.pixel((1,1)) # draw at one coordinate
# db.rect((2,2), (5,4)) # draw a rectangle
# img = db.img() # return the drawn image
# #db.reset() # reset the field again

# print(img)

# db = MagicDrawingBoard(6, 4)
# #db.pixel((1, 1))
# db.rect((2, 2), (5, 4))
# string_questionmark = numpy.array2string(db.board, separator='')
# print(((string_questionmark[1:-1])))
# class PublicTestSuite(TestCase):

    # def test_example(self):
        # db = MagicDrawingBoard(6, 4)
        # db.pixel((1, 1))
        # db.rect((2, 2), (5, 4))
        # actual = db.img()
        # expected = "\n".join(["000000",
        #                       "010000",
        #                       "001110",
        #                       "001110"])
        # self.assertEqual(expected, actual)