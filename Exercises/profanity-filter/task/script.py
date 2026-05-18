#!/usr/bin/env python3
import math
import sys
sys.stdout.flush()

# The signatures of this class and its public methods are required for the automated grading to work. 
# You must not change the names or the list of parameters. 
# You may introduce private/protected utility methods though.
class ProfanityFilter:

    def __init__(self, keywords, template: str):
        self.keywords = sorted(keywords,key =len, reverse= True)
        self.template = template

    def censor_length(self, profanity):
        prof_len = len(profanity) 
        temp_len = len(self.template)
        cen_factor = math.ceil(prof_len / temp_len)
        censor = cen_factor * self.template
        return censor[:len(profanity)], prof_len

    def filter(self, msg):
        for profanity in self.keywords:
            profanity, low_msg = profanity.lower(), msg.lower()
            if profanity in low_msg:
                censor, prof_len = self.censor_length(profanity)
                while low_msg.find(profanity) != -1:
                    i = low_msg.find(profanity)
                    new_message = msg[:i] + censor + msg[i+prof_len:]
                    msg = new_message
                    low_msg = msg.lower()
        return msg


# You can play around with your implementation in the body of the following 'if'.
# The contained statements will be ignored while evaluating your solution.
if __name__ == '__main__':
    f = ProfanityFilter(["apple", "banana", "watermelon", "plum", "peach"], "<3!")
    msg = "Man i just adore fruits, like apple, peach, watermelon.. plums!"


    expected = "Man i just adore fruits, like apples, peachs, watermelons.. plums!"
    actual = f.filter(msg)
    print(actual, expected)

    # f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    # msg = "AbC deFHLhI masTard jkLSdfmnomastard"
    # expected = "AbC deFHLhI ?#$?#$ jkLSdfmno?#$?#$"
    # actual = f.filter(msg)
    # print(actual, expected)
    
    # f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    # offensive_msg = "abc defghimastardjklmno"
    # clean_msg = "abc defghi?#$?#$?jklmno"
    # clean_msg = f.filter(offensive_msg)
    # print(clean_msg)

    # f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    # offensive_msg = "abc defghi mastard jklmno"
    # clean_msg = f.filter(offensive_msg)
    # print(clean_msg)  # abc defghi ?#$?#$? jklmno

    # f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    # offensive_msg = "abc shot mastard grr"
    # clean_msg = f.filter(offensive_msg)
    # print(clean_msg)  # abc defghi ?#$?#$? jklmno

    # f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
    # offensive_msg = "abc defghimastardjklmno"
    # clean_msg = "abc defghi?#$?#$?jklmno"
    # clean_msg = f.filter(offensive_msg)
    # print(clean_msg)


   