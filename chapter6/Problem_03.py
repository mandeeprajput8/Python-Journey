# A spam comment is defined as a text containing following keywords: 
# ""Make a lot of money”, ""buy now”, ""subscribe this”, ""click this”. Write a program 
# to detect these spams.


p1="Make a lot of money" 
p2="buy now" 
p3="subscribe this"
p4="click this"

spam= input("Write the comment for which you want to check the authetencity for:\n")\

# using the "in" keyword to check for specific characters(as mentioned in p1,p2,p3 and p4) 
# in the user entered comments. "in" keyword is also used in for loops to iterate a variable 
# over a particular range.

if((p1 in spam) or (p2 in spam) or (p3 in spam) or (p4 in spam)):
    print("This comment is a spam.")
else:
    print("The comment is not a spam and is authentic. ")

print("\nThank you for showing interest in the spam detection program. ")
