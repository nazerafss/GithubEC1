# class Student:
#     def __init__(self, name,age,grade):
#         self.name = name
#         self.age =  age
#         self.grade= grade

#     def display_info(self):
#         print(f"{self.name} welcome , age:{self.age}, grade :{self.grade}")

# # Create a car object
# student1 =Student ("Afshana", "25","A++")
# student1.display_info()  
  ###########OPERATOR-OVERLOADING#####################
class Point:
    def __init__(self,x,y,z):
        self.x=x
        self.y=y
        self.z=z
    def __add__(self,other):
        return Point(self.x + other.x , self.y + other.y,self.z +other.z)
    def __str__(self):
        return f"{self.x,self.y,self.z}"

p1=Point(2,4,5)
p2=Point(5,6,6)
p3=p1+p2
# print(p3.x,p3.y)
print(f"Addition of {p1} and {p2} is {p3}")  
# p4=p1*p2
# print (p4)    