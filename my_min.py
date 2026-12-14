# The function my_min gets a list of numbers and returns
# the minimum without using the min function.

def my_min(alist):
    minimum = alist[0]
    for elem in alist:
        if elem < minimum:
            minimum = elem
    return minimum
