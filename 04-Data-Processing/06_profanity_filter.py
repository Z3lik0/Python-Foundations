#!/usr/bin/env python3
import math

# The signatures of this class and its public methods are required for the automated grading to work. 
# You must not change the names or the list of parameters. 
# You may introduce private/protected utility methods though.
class ProfanityFilter:

    def __init__(self, keywords, template:str):
        self.keywords = keywords
        self.template = template

    def censor_length(self, profanity):
        prof_len = len(profanity) 
        temp_len = len(self.template)
        cen_factor = math.ceil(prof_len / temp_len)
        censor = cen_factor * self.template
        return censor[:len(profanity)]

    def filter(self, msg):
    
        for profanity in self.keywords:
            profanity = profanity.lower()
            if profanity in msg.lower():
                censor = self.censor_length(profanity)
                msg = msg.replace(profanity,censor)
        return msg
                

# You can play around with your implementation in the body of the following 'if'.
# The contained statements will be ignored while evaluating your solution.
if __name__ == '__main__':
    f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    offensive_msg = "abc defghi mastard jklmno"
    clean_msg = f.filter(offensive_msg)
    print(clean_msg)  # abc defghi ?#$?#$? jklmno

    f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    offensive_msg = "abc shot mastard grr"
    clean_msg = f.filter(offensive_msg)
    print(clean_msg)  # abc defghi ?#$?#$? jklmno