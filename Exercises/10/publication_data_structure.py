#!/usr/bin/env python3

# The signatures of this class and its task methods are required for the automated grading to work.
# You must not change the names or the list of parameters.
# You may introduce grading/protected utility methods though.
class Publication:

    def __init__(self, authors, title, year):
        self.authors = authors
        self.title = title
        self.year = year

    def __hash__(self) -> int:
        return hash((tuple(self.authors), self.title, self.year))

    # To implement the required functionality, you will also have to implement several
    # of the special functions that typically include a double underscore.
    # We've provided a starting point for one of the operators:
    
    # def __ge__(self, other) -> bool:
    #     if not isinstance(other, Publication):
    #         return NotImplemented
    #     alpha_order = sorted([self,other])
    #     if self.authors == other.authors:
    #         if self.title == other.title:
    #             return self.year > other.year


    #         title_sorted = sorted([self.title,other.title])
    #         elif title_sorted[0] == self.title:
    #             return True
        


        # elif alpha_order[0] == self:
        #     return

        # if self.year >= other.year:
        #     return True
        # else:
        #     return False
    
    def __le__(self, other) -> bool:
        if not isinstance(other, Publication):
            return NotImplemented
        if self.year <= other.year:
            return True
        else:
            return False
        
    def __eq__(self, other) -> bool:
        if not isinstance(other, Publication):
            return NotImplemented
        if self.year == other.year:
            return True
        else:
            return False
        
    def __ne__(self, other) -> bool:
        if not isinstance(other, Publication):
            return NotImplemented
        if self.year != other.year:
            return True
        else:
            return False
        
    def __lt__(self, other) -> bool:
        if not isinstance(other, Publication):
            return NotImplemented
        if self.year < other.year:
            return True
        else:
            return False

    def __gt__(self, other) -> bool:
        if not isinstance(other, Publication):
            return NotImplemented
        alpha_order = sorted([self,other])
        if self.authors == other.authors:
            if self.title == other.title:
                return self.year > other.year
            else:
                title_sorted = sorted([self.title,other.title])
                return title_sorted[0] == self.title
        

        # complete this implementation and add all the other necessary operators!

    def __str__(self) -> str:
        return f'Publication({self.authors}, "{self.title}", {self.year})' 

    def __repr__(self) -> str:
        return f'{self.authors},{self.title},{self.year}'
        
# You can play around with your implementation in the body of the following if'
# The contained statements will be ignored while evaluating your solution.
if __name__ == '__main__':
    references = [
        Publication(["Gamma", "Helm", "Johnson", "Vlissides"], "Design Patterns", 1994),
        Publication(["Cockburn"], "Writing Effective Use Cases", 2000),
        Publication(["Duvall", "Matyas", "Glover"], "Continuous Integration", 2007)
    ]

    p = Publication(["Duvall", "Matyas", "Glover"], "Continuous Integration", 2007)
    s = "Publication([\"Duvall\", \"Matyas\", \"Glover\"], \"Continuous Integration\", 2007)"
    print(s)
    print(p)
    print(str(p) == s)

    p1 = Publication(["A"], "B", 1234)
    p2 = Publication(["A"], "B", 1234)
    p3 = Publication(["B"], "C", 2345)
    print(p1 == p2)  # True
    print(p2 == p3)  # False
    print(p3 > 12)
    

    # sales = {
    #     p1: 273,
    #     p2: 398,
    # }
