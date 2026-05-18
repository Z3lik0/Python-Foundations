class MagicDrawingBoard:
    def __init__(self, length, dimensions):
        if dimensions <= 0 or length <= 0:
            raise Warning("These dimensions are invalid.")
        self.dimensions, self.length = dimensions, length 
        self.board = [[0] * length for _ in range(dimensions)]

    def pixel(self, coordinate):
        x, y = coordinate
        if not isinstance(x, int) or not isinstance(y, int):
            raise Warning("Invalid pixel coordinates: Coordinates must be integers.")
        
        if 0 <= x < self.length and 0 <= y < self.dimensions:
            self.board[y][x] = 1
        else:
            raise Warning("Invalid pixel coordinates: Out of bounds.")
        
        return self.board

    def rect(self, upper, lower):
        ux, uy = upper
        lx, ly = lower

        if not (0 <= ux < self.length and 0 <= uy < self.dimensions and
                0 < lx <= self.length and 0 < ly <= self.dimensions and
                ux < lx and uy < ly):
            raise Warning("Invalid rectangle coordinates: Out of bounds or invalid rectangle.")
        else: 
            for x in range(ux, lx):
                for y in range(uy, ly):
                    self.pixel((x, y))
        
        return self.board

    def img(self):
        rows = [''.join(map(str, row)) for row in self.board]
        return '\n'.join(rows)

    def reset(self):
        self.board = [[0] * self.length for _ in range(self.dimensions)]

if __name__ == '__main__':
    db = MagicDrawingBoard(6, 4)
    db.rect((1,1), (4, 3))
    print(db.img())
