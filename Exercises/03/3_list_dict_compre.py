# #!/usr/bin/python3
from string import ascii_lowercase 

# words = ["apple", "mountain", "river", "asteroid", "armadillo", "guitar",
#          "sapphire", "keyboard", "planet", "mango", "mirror", "jazz", "robot",
#          "lighthouse", "pineapple", "wizard", "cloud", "penguin", "spaghetti", "anina","ERueske3p", "ENigma"]

# def words_with_length(length):
#     return [word for word in words if len(word) == length]

# def words_containing_string(s):
#     return [word for word in words if s.lower() in word.lower()]

# def words_starting_with_character(c):
#     return [word for word in words if word[0] == str(c).lower()]

# def words_with_matching_ends():
#     return [item for item in words if item[0] == item[-1]]

# def words_with_unique_characters():
#     return [item for item in words if len(set(item)) == len(item)]

# def count_unique_characters():
#     return {word: len(set(word)) for word in words}

# def dictionary():
#     return {ascii_lowercase[n]: words_starting_with_character(ascii_lowercase[n]) for n in range(26)}   

# # Test your functions here if needed


#!/usr/bin/python3

words = ["apple", "mountain", "river", "asteroid", "armadillo", "guitar", 'clarinette',
         "sapphire", "keyboard", "planet", "mango", "mirror", "jazz", "robot",
         "lighthouse", "pineapple", "wizard", "cloud", "penguin", "spaghetti"]

def words_with_length(length):
    '''this one just serves as an example'''
    return [word for word in words if len(word) == length]

def words_containing_string(s):
    return [word for word in words if s in word]

def words_starting_with_character(c):
    return [word for word in words if word.startswith(c)]

def words_with_matching_ends():
    return [word for word in words if word[-1] == word[0]]

def words_with_unique_characters():
    return [word for word in words if len(set(word)) == len(word)] #sets are the heroes of this task $-$

def count_unique_characters():
    return {word: len(set(word)) for word in words}
    

def dictionary():
    return {letter: [word for word in words if word.startswith(letter)] for letter in ascii_lowercase}


# print(words_containing_string('n'))
# print(words_starting_with_character('c'))
# print(words_with_matching_ends())
#print(words_with_unique_characters())
#print(count_unique_characters())
#fffprint(dictionary())



