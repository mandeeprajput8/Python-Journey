# old method not widely used but still seen in some programs 
# now f string is used widely which was introduced from python 3.6 onwards

print("{} is my best friend and we are together since {}".format("Sunaina", 2008))


# now suppose i want to switch the values of these format values, so i will put number in the  bracket, by default the format value sunaina is given number of 0 and 2008 as 1 and initially the number for the above print statement is 0,1 so we will change that here

print("{1} is my best friend and we are together since {0}".format("Sunaina", 2008))