# this is the main module, where the code is written and the program runs

# this python file contains the main code and if i run the code directly from here then it means that the __name__ = '__main__'
# and if i create another python file and import this python code to that file then the __name__ != '__main__', it will then become the module which is importing the source code from another file

def myFunc():
    print("Hola Amigos!")
myFunc()
print(__name__)

if __name__=="__main__":
    # If we directly execute the python file which has the main code, then only print this line
    print("We are directly running this code.")