from random import shuffle
from Class_MovieNight import MovieNight


candidates = ['Star Wars 1-6', 'Clone Wars', 'Ahsoka', 'Mandalorian', 'James Acaster Repertoire', ]
todays = MovieNight(candidates)

print(todays.todays_program())