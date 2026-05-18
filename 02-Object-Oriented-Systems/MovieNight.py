from random import shuffle

candidates = ['Star Wars 1-6', 'Clone Wars', 'Ahsoka', 'Mandalorian', 'James Acaster Repertoire', ]


class MovieNight:
    def __init__(self, movies):
        self.movies = movies
    
    def add_item(self, title):
        """method 1: add new movie to candidates"""
        self.movies.extend(title)

    def remove_item(self, title):
        """method 2: remove item from candidates"""
        self.movies.remove(title)

    def todays_program(self):
        """method 3: shuffle and pick one at random"""
        shuffle(self.movies)
        return f"Today's movie will be: {self.movies[0]}!"
    
    def show_candidates(self):
        """method 4: show which candidates are in the list"""
        return self.movies


Sesh1 = MovieNight(candidates)

print(Sesh1.todays_program())

