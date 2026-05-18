# ------------------------------------------------------------------------------------------------------------

def reverse_string(s):
    if len(s) == 0:
        return s
    else:
        return s[-1] + reverse_string(s[:-1])

# Example usage:
result = reverse_string("hello")
print(result)  # Output: "olleh"

# ------------------------------------------------------------------------------------------------------------

def power(base, exponent):
    if exponent == 0:
        return 1
    else:
        return base * power(base, exponent - 1)

# Example usage:
result = power(2, 3)
print(result)  # Output: 8

# ------------------------------------------------------------------------------------------------------------
def sum_of_digits(n):
    if n < 10:
        return n
    else:
        return n % 10 + sum_of_digits(n // 10)

# Example usage:
result = sum_of_digits(12345)
print(result)  # Output: 15

# ------------------------------------------------------------------------------------------------------------
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Example usage:
result = fibonacci(6)
print(result)  # Output: 8

# ------------------------------------------------------------------------------------------------------------

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Example usage:
result = factorial(5)
print(result)  # Output: 120
