# As mentioned in the hints, you might want to use the math package
import math

# perform the Sieve of Eratosthenes algorithm and return all primes <= n
def sieve_of_eratosthenes(n):
    if n == 0 or n == 1:
         return ['empty']
    candidates = list(range(2,n+1))
    marked = []
    primes_up_to_n = [2]
    # You need to change the functionality of this function to
    # create a (sorted) list of all primes <= n which will then be returned.
    # Use the Sieve of Eratosthenes algorithm from the description.
    # You may change the following initialization of the list to be returned.
    for num in candidates:
            for divs in range(2,math.ceil(math.sqrt(num)+1)):
                if num % divs == 0:
                    marked.append(num)
                else:
                    for factor in range(2,math.ceil(math.sqrt(num)+1)):
                        multiple = num * factor
                    marked.append(multiple)

    for all in candidates:
        if all not in marked:
            primes_up_to_n.append(all)
    # You don't need to change the following line.
    # It simply returns the list created above.
    return primes_up_to_n

# The following line calls the function and prints the return
# value to the Console. This way you can check what it does.
print(sieve_of_eratosthenes(100))
print(sieve_of_eratosthenes(0))
print("2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97.")


#chatgpt's implementation (which undoubtedly is better)
def sieve_of_eratosthenes(n):
    primes = [True] * (n + 1) #creates boolean grid
    primes[0] = primes[1] = False #because 0 and 1 are not primes by convention
    
    n_range = range(2, math.ceil((math.sqrt(n)) + 1)) #from 2 to squareroot of n (+1 bcs range doesn't consider last element)
    
    for num in n_range: 
        if primes[num] is True:
            for multiple in range(num * num, n + 1, num): #num*num until n with the step of num means that all the multiples will be marked false
                primes[multiple] = False #adding num every time ensures that we have all the multiples

    prime_numbers = [idx for idx, is_prime in enumerate(primes) if is_prime]
    if prime_numbers:
        return prime_numbers
    else:
        return ["empty"]

print(sieve_of_eratosthenes(100))