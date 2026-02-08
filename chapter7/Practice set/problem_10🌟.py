# Write a program to print multiplication table of n using for loops in reversed 
# order. 

#approach 1 : we create an empty list and append the table into it and at the end reverse the list
#appraoch 2: 
'''
1  10
2  9
3  8
4  7
5  6
6  5
7  4
8  3
9  2
10 1
if u notice the sum of all the pair corresponds to 11 .....so for the reverse order we can do something 
like (11-i) so it will be first multiplied by 10 then 9 then 8 and so on/
'''

n = int(input("Enter a number: "))

for i in range(1,11):
    print(f"{n} X {11-i} = {n*(11-i)}")