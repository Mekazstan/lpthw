tabby_cat = "\t I'm tabbled in."
perisian_cat = "I'm split\non a line."
backslash_cat = "I'm \\ a \\ cat."

fat_cat = """
I'll do a list:
\t* Cat food
\t* Fishes
\t* Catnip\n\t* Grass
"""

print(tabby_cat)
print(perisian_cat)
print(backslash_cat)
print(fat_cat)

while True:
    for i in ["/", "-", "|", "\\", "|"]:
        print("%s\r" %i)