
# You need to complete this function.
# The numbers must be valid according to description before determining friendly parity situations.
# Return the string "Invalid" if they are not valid.
def is_friendly_pair(num1, num2):
    # Check if num1 and num2 are natural numbers and different from each other
    if not isinstance(num1, int) and not isinstance(num2, int) or num1 <= 0 or num2 <= 0 or num1 == num2:
        return "Invalid"
    

    def sum_divisors(num):
            divs = set()

            for d in range(1, int(num**0.5) + 1):
                if num % d == 0:
                
                    divs.add(d)
                    divs.add(num/d)
                
            return sum(divs)

    abundancy1 = sum_divisors(num1)/num1
    abundancy2 = sum_divisors(num2)/num2

    if abundancy1 == abundancy2:
        return True
    else:  
        return False

#This line prints your method's return so that you can check your output.
print(is_friendly_pair(80, -201))

