# Write a program to print the following star pattern. 
# *** 
# * *   for n = 3 
# ***  

n = int(input("Enter n: "))
for i in range(1,n+1):
    if (i==1 or i==n): # jab tk i tumhare first row mei h aur last row mei hai tb tk print '*' till n times
        #for each column
        print("*" * n, end="")
    else: # else,
        print("*" , end="") #pehela star print kro for the elements that b/w 1 and n exlusive of 1 and n 
        print(" " * (n-2), end="") #fir (n-2) spaces chodo,why? becoz we are going to take the 2 spaces for the stars
        print("*" , end="") # then print the last *
    print("")
        