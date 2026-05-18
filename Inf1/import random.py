import random 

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
        random.shuffle(self.movies)
        return f"Today's movie will be: {self.movies[0]}!"

#method 2: remove item from candidates



candidates = ['Star Wars 1-6', 'Clone Wars', 'Ahsoka', 'Mandalorian', 'James Acaster Repertoire', ]
    
print(todays_program(candidates))