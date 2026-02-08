#2 Write a program to find out whether a student has passed or failed if it requires a 
# total_percentage
# of 40% and at least 33% in each subject to pass. Assume 3 subjects and 
# take marks as an input from the user. 

#assuming the marks that we are considering is out of 100.
a1=int(input("Enter marks: "))
a2=int(input("Enter marks: "))
a3=int(input("Enter marks: "))

total_percentage= (100*(a1+a2+a3))/300 #use the same formula we would normally use to find percentage.
# u can also use "total_percentage= (a1+a2+a3)/3"

if(total_percentage>=40 and a1>33 and a2>33 and a3>33):
    print(f"The student is PASSED! Your marks are {total_percentage}")
    print("Congratualtions! You have been promomted to the next class.")

#now for the else statement it is not necessary to specify the conditions again bcoz if wli condition fulfill nai 
#hui toh mtlb all the conditions of the IF statement are false and its opposite is true.
else:
    print(f"The student has FAILED! Your marks are {total_percentage}")
    print("Better luck next time.")
