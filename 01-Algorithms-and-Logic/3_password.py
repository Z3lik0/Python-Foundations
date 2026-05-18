#!/usr/bin/env python3
def is_valid(password):
    special_chars = ["+", "-", "*", "/"]
    if 8 > len(password) > 18:
        return False
    num_digits = sum(1 for x in password if x.isdigit())
    num_upper = sum(1 for y in password if y.isupper())
    num_lower = sum(1 for z in password if z.islower())
    num_special = sum(1 for s in password if s in special_chars)

    if num_digits > 1 and num_lower > 1 and num_upper > 1 and num_special > 1:
        return True
    return False

print(is_valid("00sdfoij32LAS**"))