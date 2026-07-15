# CHAPTER 1 
      
     #VARIABLES AND DATA TYPES



#print("Hello")                                  
#print("I am learning Python")                  #Basic program to print some statemnts
# print("B.C.A Student")                         
# print("12")
# print(23+23)

# name= "shivam" 
# age =25 
# price =100.29


# print(type(name))
# print(type(age))                            #To check the type of variable
# print(type(price))

# print("my name is : ",name)
# print("my age is : ",age)
# print("my price is : ",price)



# name= "shivam"
# old= True
# a =None
# print(type(name))                                  #To check the type casting variable
# print(type(old))
# print(type(a))      


# num1 = 10
# num2 = 20                                           #To add two numbers and print the result  
# sum =num1 + num2
# print(sum)


# Arithmetic Operators

# a =10
# b =5
# print(a+b) 
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)

#Relational ,Comparisan Operators

a=4
b=6
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

# Assignment Operators

# num = 10
# num = num +10
# # num +=10
# print(num)


# num = 10
# num = num -10
# # num -=10
# print(num)

# num = 10
# num = num *10
# # num *=10
# print(num)

# num = 10
# num = num /10
# # num /=10
# print(num)



#Logical Operators

  
# a = 50
# b = 20
# print(not False)                             #This is NOT ator
# print(a>b)


# val1 = True
# val2 = True
# print ("AND operator : =",val1 and val2)                            This is AND erator
# print(AND Operator: 1 or val2)

# a =20
# b =10
# print("OR operator : =",a>b or b<a)                  #This is OR operator


#Type canversion

# a=15
# b = 10.5
# sum = (a+b)
# print(sum)

# #Type Casting

# a= int("20")
# b = 10.5
# print(type(a))
# print(a + b)

# a = 20
# a = float(a)
# print(type(a))
      

#Input in Python

# number1 =input("Enter first number: ")
# number2 = input("Enter second number: ")
# sum = int(number1) + int(number2)

# print("The sum is:", sum)

# int = 5
# val =float(input("Enter a mumber: "))
# print(type(val) ,val)
 

# name =input("Enter your name: ")
# age = int(input("Enter your age: "))
# city =input("Enter your city: ")
# study =input("Enter  your class: ")

# print("Welcome =",name)
# print("your age is =",age)
# print("you are from =: ",city)
# print("you are in class =",study)



#CHAPTER 2

        #STRING 


# str1 = "This is a string.\nInthis python tutorial we will learn about string."
# print(str1)

#Basic string operations

            #Concatination of string

# str1 = "Shivam"
# str2 = "pandey"
#print(str1 + " " + str2)               #To cancatenate two strings with a space in between
# print(str1 +str2)

#letnth of string

# str1 = "shivam"
# str2 = "pandit"
# print(len(str1))
# print(len(str2))

#Indexing  and slicing in string

# str1 = "Shvam pandit"
# str2 = "python programming"
# char = str2[5]
# print(str1)
# print(char)

#slicing 

# str1 = "apple"
# str2 = "Hello guys"
# print(str1[7:13])


# #negative slicing

# print(str2[-3:-1])
# print(str1[-5:-2])


#String Functions


# str = "i am learning python programming"
# print(str.endswith("ing"))

# str1 = "hello sir"
# print(str1.capitalize())

# str2 = "my name is python"
# print(str2.replace("my","s"))

# str3 = "long live lie"
# print(str3.find("v"))

# str4 = "i am learning English i am learnin python  i am going to good program"
# print(str4.count("am"))

     

   #Conditional Statements

# age = 17

# if(age >= 18):
#         print("valid for voting")
# elif(age  < 18):                                 #the space count is indentation 
#         print("not valid for voting")
# else: 
#         print("invalid input")  



# marks = 60

# if(marks >= 85):
#         print("A grade")
# elif(marks >= 70):
#         print("B grade")
# elif(marks >= 50):
#         print("c grade")
# else: 
#         print("fail")                        


#nesting if statement
 
# age = 34
# 34
# if(age >= 18):
#         if(age >=21):
#             print("cannot drive")
#         else:
               
#          print("can drive")
# else:
#       print("cannot drive")


# Lists and Tuples in Python


# marks = [93, 34,234,23,234,23,23,23,23,45,45,23,23,56,454,23,23,56,76,]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(len(marks))                                               #to check the length of list
# print(marks.count(23))
# print(marks.index(23))


# marks =(48.7,34,34,12.3, 234, 23, 54, 23.5)
# print(marks[1:4])
# print(marks[0:4])                                             #to print the elements from index 0  print(marks[1:0])
# print(marks[-3:-1])


# list = ["Banana","Pineapple","Orange","grapes"]
# print(list.append("Mango"))
# print(list.sort(reverse = True))
# print(list.insert(5, "kiwi"))                                #to sort the list in reverse order
# print(list)


#Tuples in Python

# tup = (3,5,2,3,6,3,)
# print(tup)
# print(type(tup))
# print(tup.count(3))
# print(tup.index(3))


#CHAPTER 3


#Dictionary & Set

# Student = {
#     "Name" : "Shivam Pandey",
#     "programming Language" : ["Python","Java","C++"],
#     "Roll NO" : 34,
#     "Age"  : 22,
#     "collage"  : "Ramdev PG Collage Jangigand Bhadohi"
#      }

# print(Student)
# print(Student["Name"])
# print(Student["programming Language"])



#Nested Dictionary

# student = {
#      "name": "Shivam Pandey",
#       "subjects"  : {
#              "math" : 34,
#              "science" : 34,
#    "collage": "Ramdev PG Collage Jangigang Bhadohi",
        
#     } 
# }

# #Dictionary Methods

# #print(student.keys())
# #print(student.values())
# #print(student.items())
# #print(student.get("name"))
# #student.update({"city": "Bhadohi"})
# print(student)


#set in Python

# set1 = {1,2,3,4,6,6,7,5}
# print(type(set1))
# print(set1)                                                                     

#empty set
# collection = set()
# print(type(collection))


#Methos of set


# set3 = {1,2,3,4,4,6,6,7,7,8}
# #set3.add(9)
# #set3.remove(3)
# #set3.clear(set3)
# #set.pop(set3)
# set3.union({10,11,12})
# print(set3)



#Loops in Python Turtle Park 

# while True:
#     print("This is an infinite loop")


    
# count = 2
# while count <= 20:
#         print("Hello")
#         count += 1

#Form number 1 to 5

# i = 1
# while  i <= 10:
#     print(3*i)        #pritn 3 table
#     i += 1



# numbs = [1,2,31,45,58,6,7,8,]

# x = 58

# i = 0
# while i < len(numbs):
#     if numbs[i] == x:
#         print("FOUND at index", i)
#     i += 1



# numbs = [1,2,3,4,5,6,7,8,]

# index = 0
# while index < len(numbs):
#     print(numbs[index]) 
#     index += 1


# i =1
# while i <= 10:
#     print(i)
#     if(i == 5):              #break the loop when i is equal to 5
#         break
#     i += 1
#     print("end of loop")




# num = (3,5,6,6,6,2,1)

# for val in num:
#     print(val)


# num = [3,54,34,23,64,64,64,23,13]

# x = 23
# idx = 0

# for val in num:
#     if (val == x):
#         print("Number found at index", idx)
     
#     idx += 1




#Range function in Python


# for i in range(10):       #range(stop)
#     print(i)

# for i in range(1,10):        #range(start,stop)
#     print(i)

# for i in range(11,7,5):          #RANGE(START,STOP,STEP)
#     print(i)
                


# for i in range(2,100,2):
#                                               even numbers from 2 to 100
#         print(i)


#pass statement in Python


# for i in range(10):
#     pass
# print("this is a pass statement")           #pass statement is used when we want to write
# a loop but we don't want to execute any code inside the loop


#File i/o Hnadling in Python

# f =open("Demo.txt","r")
# data = f.read()
# print(data)                #to read the content of the file and print it on the console
# print(type(data))
# f.close()

# f =open("Demo.txt","r")
# line1 = f.readline()                        #to read the first line of the file and print it on the console
# print(line1)

# f.close()


# f =open("Demo.txt","a")
# f .write("\nThis is a new line")            #to append a new line to the file and print it on the console
# f.close()

# f =open("Sample.txt","w")                  #creating a new file direct code makeing not goging to the file
# f.close()

# f =open("Demo.txt","r+")
# f.write("adc")
# print(f.read())                          #Replace the content of the file with new content 
# f.close()        

#deleting a file
# import os
# os.remove("sample.txt")               #to delete a file from the directory


