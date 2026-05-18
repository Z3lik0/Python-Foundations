#!/usr/bin/env python3
import string
import re

# This signature is required for the automated grading to work. 
# Do not rename the function or change its list of parameters.
def analyze(posts):
    potential_tags = []
    hash_dict = {}

    valid_chars = string.ascii_letters + string.digits
    pattern = r'#\w+'

    for post in posts: 
        potential_tags.extend(re.findall(pattern,post))

    hash_index = [post.index("#") for post in posts if "#" in post]
    space_index = [post.index(" ") for post in posts if " " in post]


    for ele in potential_tags:
        if len(ele) < 2 or ele[0] != '#' or ele[1] in string.digits:
            continue

        hashtag = ele[1:]
        if all(char in valid_chars for char in hashtag):
            hash_dict[hashtag] = hash_dict.get(hashtag, 0) + 1


    return hash_dict

posts = [
    "hi #weekend",
    "good morning #zurich #limmat",
    "spend my #weekend in #zurich",
    "#zurich <3"]
print(analyze(posts))


    # print([post[i:post[i:].find(' ')] for post in posts for i in hash_index ])
