#tuples is a collection of items/values/elements they are enclosed within the paranthisis or open brackets() separated by comma(,)
# as tuples are imumtable it mean it cant change 
# so when the data is fixed we can go with tuples

#ex1:
mytuple=(13,12,11)
print(type(mytuple))
mytuple2=()
print(type(mytuple2))
mytuple3=(10)
print(type(mytuple))

#note:when u want to create a tuple with single value it should be seperated by so that the compliler treats as tuple or just it creats an integer 
#creation of tuple
#syntax:tuplevariable=(val1,val2,val3...valn)
mytuple4=(12,'kusuma',12+3j,[1,2,3],12.6,'ece')
print(mytuple4)
#creating tuple with single element
mytuple6=(46,)
print(type(mytuple6))
#creating the tuple with the list
t=[23,45,56,"7j"]
print(t)
k=tuple(t)
print(k)
#creating the tuple with "tuple" predefined word 
t=tuple()#it consider as empty tuple
print(t)

#accessing the elements in the tuple:
#using index we can access the elements in the tuple
#index syntax(start:stop)
mytuple8=(11,22,44,55,77,(78,89),'hello')
print(type(mytuple8))
print(mytuple8[0:5])
mytuple9=([1,2,3,4,5],(6,7,8,9))
print((mytuple9[1]))

#slicing---it is used to retrive the elements from a particular range the
#syntax(start:stop:skip)s^3
mytuple10=(12,13,14,15,16,"hello","ece")
print(mytuple10[0:6:3])
#indexing are of two types:positive or forward indexing which always start with 0 from left hand side direction 
#negative indexing or backward indexing which always start with -1 from right hand direction 
mytuple11=("hello",123,456,45,34.45,56+78j,"ists","agri","ece",345.9,"dept",12,23,34,56,67,90)
print(mytuple11[-1])
print(mytuple11[7:-2:2])


# sub tuple method:
mytuple11=(12,13,14,15,(16,17,18),[12,13,14])
print(mytuple11[5][1])

#ex:2
mytuple12=([1,2,3,4],(0,1,2,3,4,5))
print(mytuple12[0][2])

 