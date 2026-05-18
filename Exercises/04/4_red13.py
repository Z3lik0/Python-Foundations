# perform a ROTn encoding
def rot_n(plain_text, shift_by):
    shifted = ""
    for letter in plain_text:
        if letter.isalpha():
            asci = ord(letter) + shift_by

            if letter.islower(): #lowers
                while asci < 97:
                    asci = asci + 26
                while asci > 122:
                    asci = asci - 26
                shifted += chr(asci)


            elif letter.isupper(): #uppercase
                while asci < 65:
                    asci = asci + 26
                while asci > 90:
                    asci = asci - 26
                shifted += chr(asci)
        else: 
            shifted += letter 

    # Make sure to return the correct result!
    return shifted
    


print(rot_n("Url v bja n phgr yvggyr png naq gur png vf pnyyrq 2!", -13))

