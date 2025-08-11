#list is a collection of elements or items or values they can be enclosed within the square brackets[] separated by comma(,)
#list methods:append,extend,count,mutability,index,pop,remove,insert
#syntax:listname.methodname()

#append method:this method is used to add the elements at the end
list=["europe","scotland","landon"]
print(list)
list.append("tamilnadu")
print(list)

#extend method:this method is used to add the element at end but as a sublist
list.extend(["paris","ladak","australlia"])
print(list)
#count method:this method counts the number of repeated elements in the list
#note:atmost it will take one argument at a time
flowers=["rose","chamanthi","jasmine","rose"]
print(flowers.count("rose"))


#mutability:changing the elements
mylist4=['hello','ece',123,34,56,36+4j]
print(mylist4)
mylist4[2]='agri'
print(mylist4)

#pop method:removes the element using index
mylist5=['kusuma',123,36+4j,'harini','roopa']
mylist5.pop(2)
print(mylist5)

#remove method:removes the elements ditectly that are present in the list
mylist5.remove(123)
print(mylist5)


#insert method:it just insert the elemts into the list
mylist7=[12,14,16,17,18,20,'tirumala','emmanni']
print(mylist7)
mylist7.insert(2,'hello')
print(mylist7)
#note:in  insert method no element is removed they just replace by element position 


#index:this method tells the position of the element it tells the  first occurence of a element 
mylist8=[22,33,44,55,66,77,88,77]
print(mylist8.index(77))
print(mylist8.index(22))

#reverse method :it just reverse the elements in the list
mylist8.reverse()
print(mylist8)

#copy:it just copy the elements in the list
mylist9=[19,20,21,22,23,24]
print(mylist9)
mylist10=mylist9.copy()
print(mylist10)

#clear:it just clear all the element in the list
print(mylist10.clear())
print(mylist10)

#sort method:it just arrange the elemnts in the sorted way
mylist11=[21,23,15,17,19]
mylist11.sort()
print(mylist11) 
mylist12=['kusuma','harini','alekhya','harika','roopa','bhavana']
mylist12.sort()
print(mylist12)
mylist13=[12,13,14,15]
mylist13.sort()
print(mylist13)
#in buit function
mylist14=[11,2,3,8,19]
print(len(mylist14))
print(max(mylist14))
print(min(mylist14))
print(sum(mylist14))

