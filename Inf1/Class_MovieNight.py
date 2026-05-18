from random import shuffle

class MovieNight:
    def __init__(self, movies):
        self.movies = movies
    
    def add_item(self, title):
        """method 1: add new movie to candidates"""
        if isinstance(title,str):
            self.movies.append(title)

        elif isinstance(title, list) or isinstance(title, tuple):
            self.movies.extend(title)

    def remove_item(self, title):
        """method 2: remove item from candidates"""
        if isinstance(title,str):
            self.movies.remove(title)

        elif isinstance(title, list) or isinstance(title, tuple):
            for n in title: 
                self.movies.remove(n)

    def todays_program(self):
        """method 3: shuffle and pick one at random"""
        shuffle(self.movies)
        return f"Today's movie will be: {self.movies[0]}!"
    
    def show_candidates(self):
        """method 4: show which candidates are in the list"""
        return self.movies


if __name__  == "__main__": 

    candidates = ['Star Wars 1-6', 'Clone Wars', 'Ahsoka', 'Mandalorian', 'James Acaster Repertoire', ]
    todays = MovieNight(candidates)
    todays.remove_item(['Star Wars 1-6', 'Clone Wars', 'Ahsoka', 'Mandalorian'])
    todays.add_item(['Coarse', 'Clones', 'Butterflies', 'Mandarins'])