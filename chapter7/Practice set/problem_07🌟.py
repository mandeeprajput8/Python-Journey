# Write a program to print the following star pattern. 
#   *  # 2 spaces aayi fir ek star aaya
#  *** # 1 space aayi fir teen stars aaya
# ***** # 0 space fir 5 stars
# for n = 3 

print("Very Very Important question. ")

'''SOLUTION
for n = 3 
the no of spaces the first star takes is (n-1) = 3-1 = 2
  *        2 spaces aayi fir ek star aaya
 ***       1 space aayi fir teen stars aaya
*****      0 space fir 5 stars

if we wanted to do it for n=5 then?

    *          4 spaces then star
   ***         3 spaces --"--
  *****        2 ------"-------
 *******       1 ------"-------
*********      0 ------"------- 
'''

n= int(input("\nEnter n: ")) #taking input from the user for how many lines the user want the star pattern for

'''
NOTE: when we add a ',end="" ' statement at the end of a print statement, what it does is, usually a new print statement starts from the next line, but when we add ' ,end="" ' then the print statement will not start
the next line, we are doing so that the spaces actually get counted and at the end 
we will add a print("\n") or print("") statement so that the pattern is visible.
This is a combination of command that we had to do so that the desired pattern is visible properly
'''

for i in range(1,n+1):
    print(" " * (n-i), end="") #the no of spaces the first star takes is (n-1) = 3-1 = 2, and in this case the i changes in the given range so, no of spaces taken is (n-i)
    # toh blank spaces ko (n-i) times lgao 
    '''
    dry run
    i=1
    spaces will be 3-1=2
    2 spaces print hogyi
    then comes the second print statement that says print "*" for odd numbers toh pehle 1,3,5 and so on
    then increment i and repeat the steps again. The next time the spaces will be only 1 and stars will be 3
    '''

    print("*" * (2*i-1), end="") #once done printing the spaces, print 'i' stars after the spaces and then increment 'i'. THE (2*i-1) IS USED TO GET THE SERIES OF A ODD NUMBER. SINCE THE STARS PRINTING HAVE 
    #AN ODD NUM PATTERN
    print("") # or print("\n")




