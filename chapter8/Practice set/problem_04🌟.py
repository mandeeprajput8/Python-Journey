# 4. Write a recursive function to calculate the sum of first n natural numbers. 

'''
sum(1) = 1
sum(2) = 1 + 2
sum(3) = 1 + 2 + 3
sum(4) = 1 + 2 + 3 + 4
sum(5) = 1 + 2 + 3 + 4 + 5
sum(n) = 1 + 2 + 3 + 4.... + (n-1) + n

basically, sum(n) = sum(n-1) + n 

WHILE SOLVING ANY QUESTION USING RECURSION THE LOGIC HAS TO BE BUILT REALLY CAREFULLY.
'''

def sum(n):
    if (n==1): # such question contains base conditions to work properly. 
        return 1
    return sum(n-1) + n
#this return value will be recursively called again and again until the end value comes to be 1, as it hits 1,
#the base condition will run and stop that recursion call there only. 
#try to visualize the factorial table of recursion to get an idea of how this call works.


n = int(input("Enter the nth number you want the sum for: "))
print(f"The sum of first {n} natural no is: {sum(n)}")

#if u want to see how the loops works for the same question, then refer to problem no 5 of chapter 7