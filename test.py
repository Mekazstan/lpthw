# Importing the newly created module
import ex25 as e

# Declaring the sentence variable
sentence = "All good things come to those who wait."

# Calling function to break sentence into words
words = e.break_words(sentence)
print(words)

# Calling function to sort the words
sorted_words = e.sort_words(words)
print(sorted_words)

# Calling function to print the first word
print(e.print_first_word(words))

# Calling function to print the last word
print(e.print_last_word(words))

# Calling function to print the first word for the sorted words
print(e.print_first_word(sorted_words))

# Calling function to print the last word for the sorted words
print(e.print_last_word(sorted_words))