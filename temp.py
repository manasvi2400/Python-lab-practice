print("Enter your number  1 or 2,1for fahrenheit to celsius,2 for celsius to farhaniet ")
x=int(input())
y=int(input("Enter your temperature"))
def ftoc(y):
    c=((y-32)*5)/9
    return c
def ctof(y):
    f=(y*9)/5+32
    return f  
if x==1:
    print("The value of", y,"in celsius is",ftoc(y))
elif x==2:
    print(ctof(y))
else:
    print("invalid input")