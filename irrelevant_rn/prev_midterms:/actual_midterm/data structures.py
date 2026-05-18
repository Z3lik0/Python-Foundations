#data structures

# Implement both functions. Change the method signatures to add parameters as specified!
# Remember to return enrollments at the end of each function!
def register(enrollments, student, course):
    if student not in enrollments or enrollments[student] == set():
        enrollments[student] = {course}
    elif student in enrollments: 
        return enrollments[student].add(course)
    else: 
        return enrollments
    return enrollments
    
def deregister(enrollments, student, course):
    if student not in enrollments:
        return enrollments
    if course in enrollments[student]:
        enrollments[student].remove(course)
        if enrollments[student] == set():
            del enrollments[student]
    return enrollments


#dict keys = matr. number
#dict


print( register(  {},                        111, "INF-1") )
print( register(  {222: {"INF-1", "BIO-2"}}, 222, "PHY-2") )
print( register(  {222: {"INF-1", "BIO-2"}}, 333, "PHY-2") )


print( deregister({222: {"INF-1", "BIO-2"}}, 222, "INF-1") )
print( deregister({222: {"INF-1"}},          222, "INF-1") )
print( deregister({222: {"INF-1", "BIO-2"}}, 111, "INF-1") )
print( deregister({},                        111, "INF-1") )