#Write a program to create a class IOString which consists of a constructor that gives a default value to variable str1. Next up create a method that gets a string as input from the user. Create another method that will print the string in the upper case. Next up create an object and call methods to get everything implemented.
#Project:

class IOSTRING:
#constructor that gives a default value to variable str1
    def __init__(self):
        self.str1=" "        
#create a method that gets a string as input from the user    
    def userinput(self):
        self.str1=input("enter a string ")
#Create another method that will print the string in the upper case
    def userprint(self):
        print("the string in uppercase is {}".format(self.str1.upper()))
s=IOSTRING()    
s.userinput()
s.userprint()