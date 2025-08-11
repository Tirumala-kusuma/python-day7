# A string is a collection of characters ,a character is simpelly a symbol ex:-the english language has 26 characters,computers dont deal with characters they deal with binary numbers.eventhough u may see characters on your screen .Internally it is store at and maniplated as a combinstion of 0 and 1.
#string elments can be accessed by indexing nad slicing:
a="sofware industry"
print(a[0:10:3])
print(a[0:12])
print(a[2:17:3])

#representaion of a string:a string can be represented in three ways using the ('),(""),(""" """)
#example:-
v='*IT'
print(type(v))
v1="cse"
print(type(v1))
v2="""ists"""
print(type(v2))

#string methods:
#syntax:-variablename method()
#1.upper method:-Converts from lower to upper case.
w="python"
print(w.upper())
#2.lower method:-Converts from upper to lower case.
w1="PYTHON"
print(w1.lower())
#3.count method:-This method is  used to count the number of repeated words in a string
m="i love python python"
print(m.count("python"))
#4.index method:-This method is used to return the index position of a string
n="vijayawada"
print(n.index('j'))
#5.strip method:this method is used to remove space
s1=" This is my book "
print(len(s1))
print(s1)
s2=s1.strip()
print(len(s2))
print(s2)
#Rstrip():-this method is used to remove space on right hand side.
s2=s1.rstrip()
print(len(s2))
print(s2)
#lstrip():-this method is used to remove space on left hand side.
s3=" I Love myself "
print(len(s1))
print(s1)
s4=s3.lstrip()
print(len(s4))
print(s4)

#formate():-The method is used to return the string in a automated/real formate.
#example:-
name="kusuma"
age=21
print("my name is {} and my age is {}".format(name,age))
name=["jai","sai","kiran"]
for i in name:
    print("hi{}thinnara?".format(i))

#find method:- which returns -1 when the string element is not present 
n="ists"
print(n.find("a"))
print(n.find("i")) 

#startswith() method:-it returns true when the string starts with given string from an existing string.
n="i love jamesbond"
print(n.startswith("i"))

#ends with() method:-it returns true when the string ends with given string from an existing string
n="i love jamesbond"
print(n.endswith("d"))

#example programe for endswith and starts with
website=["amazon.com","myntra.in","ajio.in"]
in_websites=[]  
for i in website:
    if i.endswith(".in"):
        in_websites.append(i)
print(in_websites) 

#isalpha():-checks if all the characters in the string are alphabetic or not and return the boolean values
print("openai".isalpha())
print("openai123".isalpha())#contain number
print("open ai".isalpha()) #contain space

#isalnum():checks if all characters in a string are alpha numeric(ie numbers and letters)
print("openai123".isalpha())
print("openai123".isalnum())
print("openai!".isalnum())
print("openai 123".isalnum())

#title():it just returns the given string in title formate
s="the wings of fire"
print(s.title())

#split():-which splits the given string into list
s="hello"
print(s.split())

#join():-it joins the splited into string 
s1=" ".join(s)
print(s1) 