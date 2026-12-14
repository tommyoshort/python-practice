# A function that gets a list of integers and returns a copy
# of the list where each even element is doubled.
# [5, 6, 7, 8] -> [5, 12, 7, 16]

def double_even(int_list):
    new_list = []
    for integer in int_list:
        if integer % 2 == 0:
            new_list.append(integer * 2)
        else:
            new_list.append(integer)
    return new_list
