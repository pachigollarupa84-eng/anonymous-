#Anonymous function-Anonymous functions are name less functions and we use a keyword called as lambda to create the anonymous functions
#Write a function to create a 2*x+5 where x=5
'''def value(x):
    return 2*x+5
print(value(x=5))'''

'''def value(x):
    print(2*x+5)
value(5)'''

'''def f():
    x=int(input("value"))
    print(2*x+5)
f()'''

#syntax
#a=lambda arg:expression
a=lambda x:2*x+5
print(a)

'''a=int(input("Enter a value: "))
b=lambda x:2*x+5
print(b(a))'''

#CODEGNAN
'''a="codegnan"
b=lambda x:a.upper()
print(b(a))'''

'''a=input("Enter a data: ")
b=lambda a:a.upper()
print(b(a))'''

#Python Courese
'''a="python course"
b=lambda x:a.title()
print(b(a))'''

#multiplication
'''a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=lambda a,b:a*b
print(c(a,b))'''

#firstname + lastname=fullname
'''a=input("Enter your first name: ")
b=input("Enter your last name: ")
c=lambda a,b:a+b
print(c(a,b))'''

'''a=input("Enter your first name: ")
b=input("Enter your last name: ")
c=lambda a,b:a+" "+b
print(c(a,b))'''

'''a=input("Enter your first name: ")
b=input("Enter your last name: ")
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

'''a,b=input("Enter your first and last name: ").split(" ")
c=lambda a,b:a+" "+b
print(c(a,b))'''

'''a,b=[x for x in input("Enter your first and last name: ").split(" ")]
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

#even numbers
'''a=[2,8,10,13,15,17,20,23,25,50,80,90,100]
for i in a:
    if i%2==0:
        print(i)'''

#odd numbers
'''a=[2,8,10,13,15,17,20,23,25,50,80,90,100]
for i in a:
    if i%2!=0:
        print(i)'''

#filter()
'''a=[2,8,10,13,15,17,20,23,25,50,80,90,100]
b=list(filter(lambda x:x%2==0,a))
print(b)'''

'''a=[2,8,10,13,15,17,20,23,25,50,80,90,100]
b=tuple(filter(lambda x:x%2==0,a))
print(b)'''

#[],(),{}
'''a=[]
b=()
c={}
print(type(a))
print(type(b))
print(type(c))
d=set()
print(type(d))'''

'''a=[[],(),set(),{},4,6.7,"python",5+8j,True,False]
b=list(filter(None,a))
print(b)'''

'''a=[[],(),set(),{}," ",4,6.7,"python",5+8j,True,False]
b=list(filter(None,a))
print(b)'''

'''a=[[],(),set(),{}," ",None,4,6.7,"python",5+8j,True,False]
b=list(filter(None,a))
print(b)'''

#ATM APPLICATION
'''while True:
    account = int(input("Enter account balance: "))
    card = input("Insert the card: ")
    cards = {
        "c1": 12345,
        "c2": 67890
    }
    if card in cards:
        print("Welcome Rupa")
        password = int(input("Enter your password: "))
        if password == cards[card]:
            option = input("Options: Balance_enquiry / Withdraw : ")
            if option == "Balance_enquiry":
                print("Balance in account is:", account)
            elif option == "Withdraw":
                amount = int(input("Enter amount: "))
                balance = account - amount
                print("Remaining account balance is:", balance)
                print("Thank You")
            else:
                print("Invalid Option")
        else:
            print("Invalid Password")
    else:
        print("Invalid Card")'''

'''while True:
    account = int(input("Enter  the amount: "))
    card = input("Insert the card: ")
    if card == "c":
        print("Welcome Rupa")
        password = int(input("Enter your password: "))
        if password == 12345:
            options = input("options: Balance_enquiry / Withdraw")
            if options == "Balance_enquiry":
                print("Balance in account is:", account)
            elif options == "Withdraw":
                amount = int(input("Enter your withdraw amount: "))
                balance = account - amount
                print("Remaining account balance is:", balance)
                print("Thank you")
            else:
                print("Invalid Option")
        else:
            print("Invalid Password")
    elif card == "d":
        print("Welcome Glory")
        password = int(input("Enter your password: "))
        if password == 67890:
            options = input("options: Balance_enquiry / Withdraw")
            if options == "Balance_enquiry":
                print("Balance in account is:", account)
            elif options == "Withdraw":
                amount = int(input("Enter your withdraw amount: "))
                balance = account - amount
                print("Remaining account balance is:", balance)
                print("Thank you")
            else:
                print("Invalid Option")
        else:
            print("Invalid Password")
    else:
        print("Invalid Card")'''

#map()- each object from a collection and forms a new collection
'''a=[2,6,8,9,10,20,5,60]
b=[1,4,7,12,14,70,80,90]
c=list(map(max,a,b))
print(c)'''

'''a=[2,6,8,9,10,20,5,60]
b=[1,4,7,12,14,70,80,90]
c=list(map(min,a,b))
print(c)'''

'''a=[2,6,8,9,10,20,5,60,81,91,101]
b=[1,4,7,12,14,70,80,90]
c=list(map(max,a,b))
print(c)'''

'''a=[2,6,8,9,10,20,5,60,100]
b=[1,4,7,12,14,70,80,90,100]
c=list(map(max,a,b))
print(c)'''

#1.normal
'''a=input("Data") #string
b=input("Data1")
print(a+b)'''
 
'''a=int(input("Data")) #integer
b=int(input("Data1"))
print(a+b)'''

#2.list comprehension
'''a,b=[x for x in input("enter the values").split(",")] #string
print(a+b)'''

'''a,b=[int(x) for x in input("enter the values").split(",")] #integer
print(a+b)'''


#3.normal split()
'''a,b=input("Enter the names").split(",") #string
print(a+b)'''

'''a,b=int(input("Enter the values").split(",")) #integer and error
print(a+b)'''

#4.map()
'''a,b=map(str,input("Enter the names").split(",")) #string
print(a+b)'''

'''a,b=map(int,input("Enter the values").split(",")) #integer 
print(a+b)'''

#runtime with different values/ different datatypes
'''a=list(map(int,input("Enter the values").split(",")))
print(a)'''

'''a=tuple(map(int,input("Enter the values").split(",")))
print(a)'''

'''a=set(map(int,input("Enter the values").split(",")))
print(a)'''

'''a=list(map(str,input("Enter the values").split(","))) #all data print in singke courts
print(a)'''

'''a=list(map(eval,input("Enter the values").split(",")))
print(a)'''

'''a=tuple(map(eval,input("Enter the values").split(",")))
print(a)'''

'''a=set(map(eval,input("Enter the values").split(",")))
print(a)'''

'''a=input("Enter the key value pairs") #the dict can work in list comprehension only
b=dict(i.split(":") for i in a.split(",")) #1st split for : and 2nd split for 
print(b)'''





























