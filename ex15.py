# Imports the sys module to enable use of argument variables
from sys import argv

# Assignment of argument variables
script, filename = argv

# Opening the file
txt = open(filename)

# Printing the filename
print("Here's your file %r:" %filename)

# Reading the file content
print(txt.read())

# Closing the file
txt.close()

# Requesting from the user the name of a file could be same or another which is available
print("Type the filename again:")
file_again = input("> ")

# Opening the new file
txt_again = open(file_again)

# Reading the new file content
print(txt_again.read())

# Closing the new file
txt_again.close()