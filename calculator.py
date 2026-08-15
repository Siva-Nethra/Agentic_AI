# Updated calculator
def add(num1,num2):
    add=num1+num2
    print("Result:",add)
def sub(num1,num2):
    sub=num1-num2
    print("Result:",sub)
def mul(num1,num2):
    mul=num1*num2
    print("Result:",mul)
def div(num1,num2):
    if num2==0:
        print("Cannot divide by zero")
    else:
        div=num1/num2
        print("Result:",div)
while True:
    print("Calculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice=int(input("Enter choice:"))
    if choice==5:
        break
    num1=int(input("Enter number1:"))
    num2=int(input("Enter number2:"))
    if choice==1:
        add(num1,num2)    
    elif choice==2:
        sub(num1,num2)
    elif choice==3:
        mul(num1,num2)
    elif choice==4:
        div(num1,num2)
    con=input("Do you need to coninue(Y/N)")
    if con=="N" or con=="n":
        break
# Feature branch change
    
    

