#  A list contains the multiplication table of 7. write a program to convert it to vertical string of same numbers.
'''
7
14
21
.
.
.
.

'''

# this concept involves the use of .join method 

table = [str(7*i) for i in range(1,11)] # convert the result into string as join requires the data to be in string

s = "\n".join(table)

print(s)


