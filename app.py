# Even or Odd
def even_or_odd(number):
    if number % 2 == 0:
        return("Even")
    else:
        return("Odd")

# num to str 
def number_to_string(num):
    num_str = str(num)
    return num_str

# Remove Spaces
def no_space(x):
    return x.replace(" ", "")

# vowel count
def get_count(sentence):
    vowels = "aeiou"
    get_count = 0
    for char in sentence:
        if char in vowels:
            get_count += 1
    return get_count