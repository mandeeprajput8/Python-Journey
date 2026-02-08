# understanding file operations to efficiently create and edit files
'''
# without the GOAT level function "with" keyword

This created a file for me

f = open("concept1.txt", "w")
f.write("Hello this is the file that is being written using the open() function.")
f.write("\nThis is the very first file that we are writing to understand the concept of file operation.")
print(f)

# since we are using the open() function, this function doesnt automatically close the file
# and we have to write a function f.close() to safely close the file so that security is in check. 

f.close() 

'''

'''
f = open("concept1.txt")

# this loop will basically read and print all the sentences and return its type 1 line at a time
# and will stop when the next line is an empty list

line = f.readline()
while(line !=""):
    print(line, type(line))
    line = f.readline()

f.close()
'''

# using the GOAT "with" statement

'''
How does the with statement helps us?
when we were not using the with statement we had to manually close the file again
and again.
Well that additional burden now gets solved when we use the with statement.
what happens here is when we use this TOOL the file automatically closes itself SAFELY
without the neeed to actually write a totally new separate function.

'''

with open("concept1.txt", "r") as f:
    text = f.readlines()
    print(text)
# now u dont have to explicitly close the file. 


