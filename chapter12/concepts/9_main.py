# concept of "if __name__='__main__' " in python

'''‘__name__’ evaluates to the name of the module in python from where the program is 
ran. 
If the module is being run directly from the command line, the ‘ __name__’ is set to 
string “__main__”. Thus, this behaviour is used to check whether the module is run 
directly or imported to another file.'''

# here __name__!='__main__'
# and this is the module as we are going to import the the main code file here


from module import myFunc
# when we run this code it will print the contents in the function myFunc and the __name__ as the name of the actual python file that contains the source code 
