def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Cannot divide by zero"
    else:
        return a/b
def per(a,b):
    return (num*percent)/100
def pow(a,b):
    return a**b
def sqrt(a):
    return a**0.5
print("--------Calculator--------")
while True:
    num1=float(input("Enter the first number: "))
    num2=float(input("Enter the second number: "))
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Percentage")
    print("6. Power")
    print("7. Square root")
    choice=input("Choose operation: ")
    if choice== "1":
        print("Ans: ",add(num1,num2))
    elif choice== "2":
        print("Ans: ",sub(num1,num2))
    elif choice== "3":
        print("Ans: ",mul(num1,num2))
    elif choice== "4":
        print("Ans: ",div(num1,num2))
    elif choice=="5":
        num=int(input("Enter the number:"))
        percent=float(input("Enter the percentage:"))
        print("Ans: ",per(num,percent))
    elif choice=="6":
        num=float(input("Enter the number:"))
        power=float(input("Enter the power:"))
        print("Ans: ",pow(num,power))
    elif choice=="7":
        num=int(input("Enter the number:"))
        print("Ans: ",sqrt(num))
    else:
        print("Invalid choice")
    con=input("Do u want to continue?(Yes/No): ")
    if con.lower()!="yes":
        print("END")
        break
