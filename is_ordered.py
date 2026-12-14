# A function that returns True if a list is ordered in
# increasing order, False otherwise.
# [4, 6, 8, 10] -> True    [4, 6, 8, 6] -> False

def is_ordered(alist):
    for i in range(len(alist) - 1):
        if not alist[i] <= alist[i + 1]:
            return False
    return True
