# #######functions###############

# def add(num1,num2):
#     print(num1+num2)
# def add(num1,num2):
#     return(num1+num2)


# def square(num):
#     return( num ** 2)
# num=int(input("Enter a number"))    
# print(square(num))

# print("Function with no values")
# def value():
#     return(42)
# print(value())

# print("True or false")

# def even(no):
#     if (no%2==0):
#         return True
#     else:
#         return False
    
# no=int(input("Enter the number:"))
# print(even(no)) 

# def length(str):
#     return(len(str))

# str=input("Enter the string :")
# print("The length is",length(str))


# def reverse(str2,str3):
#     print("Reverse of the string is ",str2[::-1])
#     print("Reverse of the 2nd string is ",str3[::-1])

# str2=input("Enter the 1st string:")
# str3=input("Enter the 2nd string:")
# reverse(str2,str3)

# def multiply(a,b,c):
#     return (a*b*c)
# a=int(input("Enter 1st number:"))
# b=int(input("Enter 2nd number:"))
# c=int(input("Enter 3rd number:"))
# print(multiply(a,b,c))


# fruits=('apple','banana','mango','cherry','mango')
# print(fruits[-1]) #cherry
# print(type(fruits)) #<class 'tuple'>
# # fruits=['apple','banana','mango','cherry']
# # print(type(fruits)) #<class 'list'>

# for fruit in fruits:
#     print(fruit)

# print(fruits.count("mango"))
# # print(fruits.index("mango"))
# # lenth=len(fruits)
# # print(lenth)

# se1={'honda','bmw','audi'}
# se2={'bmw','suzuki'}
# print(type(se1))
# union=se1.union(se2)
# print(union)
# intersection=se2.intersection(se1)
# print(intersection)
# diff=se1.difference(se2)
# print(diff)
# abs=se1.symmetric_difference(se2)
# print(abs)




















myself ={
    "name":"Afshana",
    "Age": 25,
    "city": "Västerås",
    "Country":"Sweden"

}

print(myself["Country"])
myself["email"]= "afshana@gmail.com"

for key,value in myself.items():
    print(f"{key}:{value}")

print("Without for loop")
print(myself.items())  #dict_items([('name', 'Afshana'), ('Age', 25), ('city', 'Västerås'), ('Country', 'Sweden'), ('email', 'afshana@gmail.com')])  
print(myself.keys()) #dict_keys(['name', 'Age', 'city', 'Country', 'email'])
myself["email"]= "afshana123@gmail.com"
print(myself["email"])
for key,value in myself.items():
    print(f"{key}:{value}")
print(myself.get("Age"))
# #name:Afshana
# Age:25
# city:Västerås
# Country:Sweden
# email:afshana123@gmail.com
import sys

print("Enter your paragraph (press Ctrl+D or Ctrl+Z then Enter to finish):")
str = sys.stdin.read()
find=input("Enter the word you want to find the occurence:")
count=0
word_count={}
for find1 in str.split(): # number of occurence of a single word
  if find1==find:
    count+=1
print(f"The word {find} appears {count} times")    

######## To find a count###########
for find1 in str.split():
  word_count[find1]=word_count.get(find,0)+1
print(word_count)  

if count>=4:
  print("The Customer loves the product")
else:
  print("Improvement is needed")  