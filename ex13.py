# from sys import argv

# script, first, second, third = argv

# print("The script is called:", script)
# print("Your first varibale is:", first)
# print("Your second variable is:", second)
# print("Your third variable is:", third)

from sys import argv

filename, firstName, lastName, middleName = argv

print("You just opted to access the file %s for %s %s:" %(filename, firstName, lastName))
access = input("Enter y/n to proceed or exit program: ")

if access == 'y':
    print("""
    STUDENT RECORD
Filaname: %s
Student First Name: %s
Student Last Name: %s
Student Middle Name: %s

Remark: The student has been properly vetted and is viable to take the exam.
          """ %(filename, firstName, lastName, middleName))
else:
    exit()