# name = "Afshana"
# print(name)
######################CASTING######################
# a = int(input('Enter number 1'))
# b = int(input('Enter number 2'))
# c = a+b
# print("num 1 is ",a)
# print("num2 is ",b)
# print(c)
######################IF######################################
# if a == 1:
#     print("a is 1")
# else:
#     print("a is not 1") 

# Gender = str(input("Enter your Gender(m /f:)"))

# num = 12.5
# float = int(num)
# print(num,float)
##################TYPE-CASTING############################
# str= '5000'
# int=int(str)
# print(int)
# print(str)

###################INPUT##################################
# 
# name = input("Enter your age:")
# print("Hey " + name +"!!!")30
# print("Bye",name) 
# print(type(name))
####################Slicing####################### starts from 0
# name = "Afshana Shaliga is programming this python code"
# print(name[3])
# print(len(name))
# print(name[::-1]) # agilahS anahsfA. Prints the string in reverse order.
# print(name[-11::-1]) #ahsfA
# print(name[-1::-8])
######################################################
# name = "Afshana is programming this python code"
# print(name[0:4]) #Afsh
# print(name[4:19]) #ana is programm
# print(len(name))  #39
# #print(name[39]) #IndexError: string index out of range THOUGH THE LENGTH IS 39 it starts with 0 do (n-1)
# print(name[38]) #e
##################CALCULATOR##################################5
# a = input('Enter number 1 :')
# b = input('Enter number 2 : ')
# print("num 1 is ",a)
# print("num 2 is ",b)
# x=int(input("Enter the number for the operation \n 1. Addition \n 2.Subraction \n 3.Multiplication \n 4.Division \n INPUT :" ))
# if x == 1:
#     print("your Sum is",int(a) + int(b))
# elif x == 2 :
#     if a > b :
#         print("Subtraction of the numbers",int(a)-int(b))
#     else:
#          print("Subtraction leads to negative number") 
# elif x == 3 :         
#     print("The multiplication is ",int(a)* int(b))
# elif x==4 :          print("The Division is ",format(int(a)/ int(b),".2f"))   
# else:
#     print("Enter the correct value:!!!")
###################### ################################
# name=input("enter your name:")
# age=input("Enter your age :")
# country=input("Enter your country:")
# print(f"Hey {name},How are you?? Glad you are {age} years old and living in {country}.")
#greet=f"Hello my name is {name} , I'm {age} old and I currently live in {country}."
#greet1="Hello my name is {} , I'm {} old and I currently live in {}.".format(name,age,country)
#print(greet,"\n",greet1)
# upper=name.upper()
# lower=name.lower()
# replace=country.replace("country","India") # replace command only words on specifed text else it willnot work
# print(upper,lower,replace)
# print(greet)
# greet_split=greet.split()
# print(greet_split)
############OUTPUT############
# enter your name:afshana
# Enter your age :25
# Enter your country:country
# Hello my name is afshana , I'm 25 old and I currently live in country. 
#  Hello my name is afshana , I'm 25 old and I currently live in country.
# AFSHANA afshana India ( replaced)
# Hello my name is afshana , I'm 25 old and I currently live in country.
# ['Hello', 'my', 'name', 'is', 'afshana', ',', "I'm", '25', 'old', 'and', 'I', 'currently', 'live', 'in', 'country.']
##########################
# a=1
# b=2
# c=3
# d=4
# e=(a+b)*d//c
# print(e)

# name1="Afshana"
# name2="Shaliga"
# print(name1==name2)
# print(name1!=name2)
#################PALINDROME####################
# s=input("Enter a String :")
# if s==s[::-1]: #Using Slicing 
#     print(f"The given string {s} is a palindrome.")
# else:
#     print(f"The given string {s} is not a palindrome.")    
###################################################
# i=0
# s=input("Enter the string:")
# j=len(s)-1   
# palindrome=True
# while i <j : #### using conditional statements
#     if s[i]!=s[j]:
#         palindrome=False
#     break
#     i+=1
#     j-=1    
# if(palindrome):
#     print(f"The given string {s} is Palindrome")
# else:
#     print(f"The given string {s} is not a Palindrome")        
#########################
# s=input("Enter the string: ")
# s_rev="".join(reversed(s)) #Reverse function
# if s ==s_rev:
#     print("PAlindrome")
# else:
#     print("Not a Palindrome")    

########################### print even #################
# i=0
# k=0
# j=int(input("Enter the stop value for the range:"))
# for i in range (1,j+1):
#     if(i<=j):
#      if(i%2==0):
#         print(i)
#         k+=1
        
#     i+=1
# print(f"There are {k} even numbers in the given range")    