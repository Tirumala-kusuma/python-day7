#dictionary:-a dictionary in python is declared by enclosing a comma separated list of key value pairs using {}'dictionaries are mutable ie we can change ,add,remove items from the dictionary that has been created
#duplicates are not allowed ,dictionaries cannot have two items with same key.
#the values in the dictionary can be of any type while the keys must be immutable like num,tuples,strings,this mean dictionary keys are unique and case sensitive.
#creation of dictionaries:-
#1.empty dictionary:-
c1={}
print(type(c1))
#2.key values:-
mydict={1:"kusuma",2:"rjy"}
print(type(mydict))
#accessing the elments in dictionary :using the keys we can get the values of dictionary
d2={100:'hima',200:"sai","phone":7981828438,"place":"rjy"}
print(d2[100])
print(d2["phone"])

#updating the dictionaries:using the keys we can update the dictionary
d2[100]="sunny"
print(d2)
#dictionary methods:to acces the methods
#syntax:-variablename.methodname
#get()method:-returns the value of a specified key
m={"name":"ria",'sno':1,"phoneno":7981828438}
print(m)
print(m.get("name"))
print(m.get("phoneno"))
#key():this method is used to get only keys in a dictionary
print(m.keys())
#values():-this method is used to retrieve the values in the dictionary
print(m.values())
#item():this method is used to get all the available items
print(m.items())
#updating the dictionary into list:-
print(list(m))
#in this particular scenario by converting the dictionary into list we can get only keys.
#update()method:- to update any new key value pairs for an existing dictionary we use this update method.
m.update({"food":"biryani"})
print(m)
#pop()method:-this method is used to delate the keys in the dictionary
m.pop('sno')
print(m)