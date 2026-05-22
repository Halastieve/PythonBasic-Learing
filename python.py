#All data in python is object
#data store in memory not in variable(loacation)
#Name of variable can star with (a-z or A-Z) OR underscore _
#We can not include the name of variable with special charctr
a,b,c=1,2,3 #three variable with three values a=1,b=2,c=3
print(a)
print(b)
print(c)

first_name="Hala"#string varible
Last_name='Stieve'
age=19#int varible
MyGPA=4.844 #float vaible
Boolean=True #boolean varible
print("My name is:"+first_name+" "+Last_name)#concatenation
print('My age is '+str(age))
print("My GPA:"+str(MyGPA))
print("Is Hala genius?"+str(Boolean))
print(2==4) #Print True OR False?

#To print the type of data
print(type(age)) #int
print(type(MyGPA)) #float
print(type(first_name)) #string
print(type([1,2,3])) #list
print(type((1,2,3))) #tuple
print(type({"one" : 1,"two" : 2,"three" :3})) #dictionary
print(type(2==2))#boolean is logical?

