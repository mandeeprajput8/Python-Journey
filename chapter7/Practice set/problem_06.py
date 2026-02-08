# Write a program to calculate the factorial of a given number using for loop. 

#factorial for a number 5 is --> 5!= 5X4X3X2X1

n = int(input("Enter a number: "))
product= 1 #product krte waqt initialize by 1 and add krte wqt initialize by 0
for i in range(1,n+1):
    product = product *i
print(f"The factorial for the number is {n} is {product}")

'''
DRY RUN OF CODE-->

product intially is 1
multiply kra, 
product * i (i=1)
new value of prod remains the same 1
i increments 
1*2
2*3
6*4
24*5
and finally factorial of is 120, THE ANSWER.
'''