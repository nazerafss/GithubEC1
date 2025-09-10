# a=int(input("Enter the number"))
# if a==0:
#     print("The number is 0")
# elif 1< a <10:
#     print("The number is in range 1 t0 10")
# elif a<=20:
#     print("The number is range 11 to 20")
# else:
#     print("The number is  greater than 20")        

# a= int(input("enter a number"))
# if 5<= a<=15:
#     print("The number  is between 5 and 15")
# else:
#     print("The number is not in the range 5 to 15")  

# month=int(input("enter the month from (1-12)"))
# if month ==0 or month >=13:
#     print("Enter a correct number")
# elif 3>=month>=5:
#      print("Huray!!! you are in Spring season")
# elif 6>=month>=8:
#       print("Huray!!! you are in Summer season")   
# elif 9>=month>=11:
#      print("Huray!!! you are in Autumn season")   
# elif month ==12 or month ==1 or month==2:
#      print("Huray!!! you are in Winter season")
            

# a=int(input("Enter the number"))
# if a==0:
#     print("The number is 0")
# elif a<0:
#     print("The number is negative")
# else:
#     print("The number is positive")       


# ##########Odd or even############
# a=int(input("Enter 1st number"))
# if a%2==0:
#     print("The number is even")
# else:
#     print("The number is odd")     
##############################################
#there are 3 subjects.
# take inputs from user.
# if the student gets less than 50 mi
# in any one subjects
# then he failed the exam
# else he passed
##############################################
# num1=int(input("Enter mark in 1st sub:"))
# num2=int(input("Enter mark in 2nd sub:"))
# num3=int(input("Enter mark in 3rd sub:"))
# count=0
# if num1 <50:
#     count+=1
# if num2<50:
#     count+=1
# if num3<50:
#     count+=1
# if count == 1:
#     print("You have passed")
# else:
#     print("You have Failed")
# ###########Another OR operator########
# if num1<50 or num2<50 or num3<50:
#     print("You have failed")
# else:
#     print("You have Passed")    
##################find a substring################

sentence = input("Enter your review of the product in 5 words ")
find=input("Enter the word you want to search")
# if "hate" in sentence or "bad" in sentence:
#     print("Sorry we will improve")
# if "love" in sentence or "good" in sentence:
#     print("Glad you loved it")  
if find in sentence:
    print(f"The word {find}:Found!!!!")
else:
    print(f"The word {find}:Not Found!!!!!")      
print("Thanks for the feedback")
