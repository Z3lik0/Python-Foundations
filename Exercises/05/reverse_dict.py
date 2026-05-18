# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!
def invert(d):
    new_d = {}
    # new_keys = sorted(list((d.keys())))
    # new_vals =  sorted(list(set((d.values()))))
    for k, v in d.items():
        if v not in new_d:
            new_d[v] = [k]
        elif v in new_d and new_d[v] != k: 
            new_d[v].append(k)
            new_d[v] = sorted(new_d[v])
    return new_d


# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!
dictionary = {"a": 1, "b": 1, "c": 3} # should return {1: ["a", "b"], 3: ["c"]}
# dictionary = {"apple": 3, "banana": 5, "cherry": 3}
# expected = {3: ["apple", "cherry"], 5: ["banana"]}

actual = {"one": 1, "two": 2, "three": 3}
expected = {1: ["one"], 2: ["two"], 3: ["three"]}

print((invert(actual)), "\n", expected)
#print (list(set((dictionary.values()))))
