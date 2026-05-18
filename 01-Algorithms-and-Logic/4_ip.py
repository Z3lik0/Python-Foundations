#!/usr/bin/env python3

def is_valid_IPv4_octet(octet):
    """Returns True if octet represents a valid IPv4 octet, False otherwise"""
    try:
        octet = int(octet)
        return 0 <= octet <= 255
    except (ValueError, TypeError):
        return False

def is_valid_IPv4(ip):
    """Returns True if ip represents a valid IPv4 address, False otherwise"""
    list_of_strings = ip.split(".")

    if len(list_of_strings) != 4:
        return False
    else:
        for octet in list_of_strings:
            if is_valid_IPv4_octet(octet) is False:
                return False
            else:
                continue
    return True
    
def is_valid_IPv6_hextet(hextet):
    """Returns True if hextet represents a valid IPv6 hextet, False otherwise"""
    try:
        min, max, hextet = int('0',base=16), int('FFFF',base = 16), int(hextet, base = 16)
        return min <= hextet <= max
    except (TypeError, ValueError):
        return False


def is_valid_IPv6(ip):
    """Returns True if ip represents a valid IPv6 address, False otherwise"""
    hextets = ip.split(':')

    # Check if there are exactly 8 hextets
    if len(hextets) != 8:
        return False

    # Check if each hextet is valid
    for hextet in hextets:
        if is_valid_IPv6_hextet(hextet) is False:
            return False

    return True

def is_valid_IP(ip):
    """Returns True if ip represents a valid IPv4 or IPv6 address False otherwise"""
    if is_valid_IPv4(ip) is False and is_valid_IPv6(ip) is False:
        return False
    if is_valid_IPv4(ip) is True or is_valid_IPv6(ip) is True:
        return True


if __name__ ==  "__main__":

    IPv4_OCTET = "255"
    IPv4_OCTET_INVALID = "hello"

    IPv4 = "127.0.0.1"                 
    IPv4_INVALID = "200.hi.0.hello "         

    IPv6_HEXTET = "12"
    IPv6_HEXTET_INVALID = "gggg"  

    # IPv6 = "2001:0db8:85a3:0000:0000:8a2e:0370:7334"
    # IPv6 = "2001:db8:3333:4444:5555:6666:7777:8888"
    IPv6 = "2001:db8:3333:4444:CCCC:DDDD:EEEE:FFF"
    IPv6_INVALID = "2001:0db8:85a3:0:0000:8a2e:0370:7334:1234"         

    IP = "192.168.1.1"
    IP_INVALID = "A string that is not a valid IP"

#octets
    print(f'octet True: {is_valid_IPv4_octet(IPv4_OCTET)}')
    print(f"octet False: {is_valid_IPv6('2001:0db8:85a3:0:0000:8a2e:0370:7334:1234')}")
#hextets

    print(f'hextet True: {is_valid_IPv6_hextet("0db8")}')
    print(f"hextet False: {is_valid_IPv6('2001:0db8:85a3:0:0000:8a2e:0370:7334:1234')}")


# #ipv4 
#     print(f'IPv4 True: {is_valid_IPv4(IPv4)}')
#     print(f"IPv4 False: {is_valid_IPv4('2001:0db8:85a3:0:0000:8a2e:0370:7334:1234')}")

#ipv6
    print(f"IPv6 True: {is_valid_IPv6('2001:db8:3333:4444:5555:6666:7777:8888')}")
    print(f"IPv6 False: {is_valid_IPv6('2001:0db8:85a3:0:0000:8a2e:0370:7334:1234')}")

# #ip
#     print(f'IP True: {is_valid_IP("251.23.11.2")}')
#     print(f"IP False: {is_valid_IP('')}")
