def add(a,b):
    sum=a+b
    print(f"The sum of {a} and {b} is {sum}")
def sub(a,b):
    subs=a-b
    print(f"The subtraction of {a} and {b} is {subs}")
def mult(a,b):
    multy=a*b
    print(f"The product of {a} and {b} is {multy}")
def div(a,b):
    if b==0:
        print("Cannot be divised by 0")
    else:
     divi=a/b
     print(f"The division of {a} and {b} is {divi}")  
while True:  
 print("\n----MENU----")
 print(" 1-Add")
 print(" 2-Subtract")
 print(" 3-Multiply")
 print(" 4-Divide")
 print(" 5-Exit \n")
 num=int(input("Choose an operation :")) 
 if num==5:
       print("Exiting the operations")
       break
 if num==1 or num==2 or num==3 or num==4 or num==5:
     a=float(input("Enter a number      :"))
     b=float(input("Enter another number:"))
     if num==1:
       add(a,b)
     elif num==2:
           sub(a,b)
     elif num==3:
            mult(a,b)
     elif num==4:
           div(a,b)
 else:
     print("invalid! choose 1-5")
      
     
 
