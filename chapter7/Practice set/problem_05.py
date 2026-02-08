# Write a program to find the sum of first n natural numbers using while loop. \

n = int(input("Enter a number: "))

i=1 #starting num of natural num is 1, so initilize 'i' with 1
sum=0 #initialize the sum with 0 and we will add i into it, then increment i, check for  while condition 
    #   and then if its true, increment 'i' and then send it to the updated sum and add the new value of 'i'
    # and repeat the procedure for i<n
while(i<=n):
    sum+=i
    i+=1
print("The sum of the first n natural num is: ",sum)


# # using for loop
# n = int(input("Enter a number: "))

# sum=0 
# for i in range(1,n+1):
#     sum=sum+i
# print("The sum of the first n natural num is: ", sum)

