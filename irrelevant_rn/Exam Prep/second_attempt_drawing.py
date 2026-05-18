#!/usr/bin/env python3


class MagicDrawingBoard:
    def __init__(self, length, dimensions):
        self.dimensions, self.length = dimensions, length 
        row = [0 for x in range(length)]
        board = [row for y in range(dimensions)]
        self.board = board

    def pixel(self, coordinate):
        x, y = coordinate
        try:
            self.board[y][x] = 1
        except IndexError:
            print('Dude you realize that your board is only so big right? Choose better indices.')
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
        
        return '\n'.join(rows) 


    def reset(self):
        row = [0 for x in range(self.length)]
        board = [row for y in range(self.dimensions)]
        self.board = board


db = MagicDrawingBoard(6,4) # instantiation of a specific size
db.pixel((1,1)) # draw at one coordinate
db.rect((2,2), (5,4)) # draw a rectangle
img = db.img() # return the drawn image
#db.reset() # reset the field again
