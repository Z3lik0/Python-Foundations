#!/usr/bin/env python3

# The signatures of this class and its task methods are required for the automated grading to work.
# You must not change the names or the list of parameters.
# You may introduce grading/protected utility methods though.
class Publication:

    def __init__(self, authors, title, year):
        self.__authors = authors
        self.__title = title
        self.__year = year
    
    def __hash__(self) -> int:
        return hash((tuple(self.__authors), self.__title, self.__year))

    def get_authors(self):
        return list(self.__authors)

    def get_title(self):
        return self.__title

    def get_year(self):
        return self.__year

    def __eq__(self, other):
        if not isinstance(other, Publication):
            return NotImplemented
        return (self.__authors, self.__title, self.__year) == (other.__authors, other.__title, other.__year)

    def __le__(self, other):
        if not isinstance(other, Publication):
            return NotImplemented
        return (self.__authors, self.__title, self.__year) <= (other.__authors, other.__title, other.__year)

    def __lt__(self, other):
        if not isinstance(other, Publication):
            return NotImplemented
        return (self.__authors, self.__title, self.__year) < (other.__authors, other.__title, other.__year)

    def __ge__(self, other):
        if not isinstance(other, Publication):
            return NotImplemented
        return not self.__lt__(other)

    def __gt__(self, other):
        if not isinstance(other, Publication):
            return NotImplemented
        return not self.__le__(other)

    def __ne__(self, other):
        if not isinstance(other, Publication):
            return NotImplemented
        return not self.__eq__(other)

    def __str__(self):
            authors_str = ', '.join(map(str, self.__authors))
            return f"Publication([{authors_str}], \"{self.__title}\", {self.__year})"


# Additional testing
if __name__ == '__main__':
    references = [
        Publication(["Gamma", "Helm", "Johnson", "Vlissides"], "Design Patterns", 1994),
        Publication(["Cockburn"], "Writing Effective Use Cases", 2000),
        Publication(["Duvall", "Matyas", "Glover"], "Continuous Integration", 2007)
    ]

    p = Publication(["Duvall", "Matyas", "Glover"], "Continuous Integration", 2007)
    s = "Publication([\"Duvall\", \"Matyas\", \"Glover\"], \"Continuous Integration\", 2007)"
    print(p)
    print(str(p) == s)

    p1 = Publication(["Author"], "Title", 1234)
    p2 = Publication(["Author"], "Title", 1234)
    p3 = Publication(["B"], "C", 2345)
    print('True:', p1 == p2)  # True
    print('False:', p2 == p3)  # False


    sales = {
        p1: 273,
        p2: 398,
    }
