class BinaryTree:
    def __init__(self, key, value = 0, left = None, right = None):
        self.key = key
        self.v = value
        self.l = left
        self.r = right

    def tally(self, needle):
        if self == None:
            return 0 
            
        elif self.key == needle:
            return self.v + self.tally(self.l) + self.tally(self.r)
       
        else:
            return  self.tally(self.l) + self.tally(self.r)