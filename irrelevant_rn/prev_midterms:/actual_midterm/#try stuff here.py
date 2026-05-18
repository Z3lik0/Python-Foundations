from datetime import date

def weekday_of(date_string):
    x = date.fromisoformat(date_string)
    return x.isoweekday()
 # implement here




print( weekday_of("1998-10-25") )
print( weekday_of("2001-01-01") )













# # #try stuff here

# def venn(one, two, three): #lists
#     res = set()
#     for ele in one:
#         if ele in two and ele not in three:
#             res.add(ele)
#         else: 
#             continue
#     return res #return a set

# print( venn([1, 2, 2, 2, 3, 4], [2, 2, 3, 4], [3]))
# print( venn([1.0, "hi", 3], [1.0, 3, "hi"], [3, 1]))
# print( venn([1, 2, 3], [4, 5, 6], []))
# print( venn([1, 2, 3], [1, 2, 3], [1, 2, 3]))
#     # don't forget to return the result!

















# def strings_containing(strings, word):
#     return [x for x in strings if x.lower().find(word) != -1]



# print( strings_containing(["Hello", "there", "friend"], "he" ) )
# print( strings_containing(["abc", "cde", "DEF"], "de" ) )
# print( strings_containing(["Hello ", "there ", "friend"], "" ) )










# def classify(name,age,child,adult,senior):
#     if age < child:
#         return f"{name} is an infant"
#     elif age >= child and age <= adult:
#         return f"{name} is a child"
#     elif age >= adult and age < senior:
#         return f"{name} is an adult"
#     elif age >= senior:
#         return f"{name} is a senior"


    
# print(classify("Bobby", 4,  5, 18, 65))
# print(classify("Bobby", 5,  5, 18, 65))
# print(classify("Bobby", 25, 5, 18, 65))
# print(classify("Bobby", 70, 5, 18, 65))
# print(classify("Bobby", -70, 5, 18, 65))















# def replace_thingie(string):
#     string = string.replace("’","'")
#     return string

# string = """
# ’stupid function’
# """
# print(replace_thingie(string))

