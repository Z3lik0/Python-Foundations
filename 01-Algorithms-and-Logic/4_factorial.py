
def factorials (n):
    fctrls = 1
    for i in range(n,0,-1):
        print(i)
        fctrls = fctrls * i
        
    return fctrls
print(factorials((5)))