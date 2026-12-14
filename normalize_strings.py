# A function that gets a list of strings and normalizes it:
# extra spaces at the ends removed, initial letter uppercase.
# ["  anGelo ", " ANDrea ", "   stella "] -> ["Angelo", "Andrea", "Stella"]

def normalize_strings(string_list):
    new_list = []
    for string in string_list:
        string = string.strip()
        string = string.capitalize()
        new_list.append(string)
    return new_list
