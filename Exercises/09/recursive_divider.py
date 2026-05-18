def gcd(a, b):
    
    #all negative numbers cases
    a = abs(a)
    b = abs(b)
    
    #all zero cases
    if a == 0 and b == 0:
        raise ValueError
    elif a == 0 and b != 0:
        return abs(b)
    elif b == 0 and a != 0:
        return abs(a)
        

    else:
        print(max((a,b)), min((a,b)))
        return gcd(min((a,b)), max(a,b) % min((a,b)))
        



# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
# However, we encourage you to write tests, because then you
# can easily test many different values on every "Test & Run"!
a = 12
b = 6
print(f"greatest common divisor of {a} and {b} is = {gcd(a, b)}")
