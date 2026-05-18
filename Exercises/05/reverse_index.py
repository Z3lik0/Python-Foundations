from collections import defaultdict

# Dataset contains data that will be reverse indexed
dataset = [
    "Hello world",
    "This is the WORLD",
    "hello again"
 ] 
#nested loop to first loop through strings, then words.
# keywords has to be inside the first loop such that it gets reset for each line. (that way we can use the line's index from enumerate)

def reverse_index(dataset):
    
    index_dictionary = {}
    index = []
    for i, search in enumerate(dataset): #gets the individual strings within the list
        keywords = [] #has to be reset for every line such that the index will make sense
        keywords.extend(search.split(" ")) #splits into individual words
        for word in keywords: 
            word = word.lower()
            
            if word not in index_dictionary.keys():
                index_dictionary[word] = [i] #change these
            elif i not in index_dictionary[word]:
                index_dictionary[word].append(i) #change these
    return index_dictionary
        

    # don't forget to return your resulting dictionary

# You can see the output of your function here
print(reverse_index(dataset))


#['Hello', 'World'] expected dictionary was {'hello': [0], 'world': [1]}but the function returned {'hello': [0, 1], 'world': [1]}