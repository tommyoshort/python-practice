# A function that gets a list of strings and returns a new
# list with only the strings with a length of at least 4.
# ["abc", "qwerty", "zxc", "hello"] -> ["qwerty", "hello"]

def only_long_strings(string_list):
    new_list = []
    for string in string_list:
        if len(string) >= 4:
            new_list.append(string)
    return new_list
