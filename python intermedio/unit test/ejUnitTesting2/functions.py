def add_list(numbers):
    sum = 0
    for number in numbers:
        sum += number
    return sum


def string_flip(string):
    if isinstance(string, str) == False:
        raise ValueError("Input must be a string")
    flipped_string = ""
    for num in range(len(string)-1, -1, -1):
        flipped_string = flipped_string + string[num] 

    return flipped_string


def lower_upper_counter(string):
    upper_count = 0
    lower_count = 0
    for char in string:
        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            upper_count += 1
        elif char in "abcdefghijklmnopqrstuvwxyz":
            lower_count += 1
    print(f"There’s {upper_count} upper cases and {lower_count} lower cases")
    return (upper_count, lower_count)


def lower_upper_counter2(string):
    if isinstance(string, str) == False:
        raise ValueError("Input must be a string")
    upper_count = 0
    lower_count = 0

    for char in string:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1

    print(f"There’s {upper_count} upper cases and {lower_count} lower cases")
    return(upper_count, lower_count)


def string_word_sorter(string):
    words_list = []
    word = ""
    #this "for" separates the words in the string and puts them in a list
    for char in string:           
        if char != "-":
            word += char
        else:
            words_list.append(word)
            word = ""
    words_list.append(word)  # Add the last word to the list
    sorted_words_list = sorted(words_list)  # Sort the list of words alphabetically, I was going to do it manually, but sorted() is easier
    sorted_string = ""
    #this "for" converts the list back to a string with "-"
    for word in sorted_words_list:
        sorted_string += word + "-"
    sorted_string = sorted_string[:-1]  # Remove the last "-" from the string
    return sorted_string


def prime_numbers(numbers):
    prime_numbers_list = []
    for number in numbers:
        if number > 1:
            for i in range(2, int(number**0.5) + 1): # to check if a number is prime we need to look for factors from 2 to the sqrt of the num.
                if number % i == 0:
                    break
            else:                         #for else, when the for is not interrupted by a "break", it executes the else block(didn't now this))
                prime_numbers_list.append(number)
    return prime_numbers_list

