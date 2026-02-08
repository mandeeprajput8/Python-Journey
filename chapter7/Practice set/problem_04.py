# Write a program to find whether a given number is prime or not.
#a prime number is a number which is divisble by ONLY the number itself and 1
#in other words, prime num is a num which has only the number itself and 1 as its factors. 
n = int(input("Enter a number: "))

for i in range(2,n):
    # we will divide the user entered number by i, where i ranges from 2 to (n-1), if it is NOT divisible  
    # by any of the number in the range then it means that the user entered number is a prime number.
    if(n%i)==0: 
        print("The number is not Prime.")
        break #otherwise it will print the print statement for 'n'(user entered number) no of times 
else: #used the for-else statement 
    print("The entered number is a Prime number. ")
