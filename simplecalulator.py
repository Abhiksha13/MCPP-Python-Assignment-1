def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "Error: Cannot divide by zero."
    return a/b

while True:
    print("\n---SIMPLE CALCULATOR---")
    print("1.ADD")
    print("2.SUBTRACT")
    print("3.MULTIPLY")
    print("4.DIVIDE")
    print("5.EXIT")

    choice=input("Enter your choice:")

    if choice=="5":
        print("Thank you for using the calculator")
        break
    if choice in ("1","2","3","4"):
        num1=float(input("Enter the first number:"))
        num2=float(input("Enter the second number:"))

        if choice=="1":
            print("Result:",add(num1,num2))
        elif choice=="2":
            print("Result:",subtract(num1,num2))
        elif choice=="3":
            print("Result:",multiply(num1,num2))
        elif choice=="4":
            print("Result:",divide(num1,num2))
    else:
        print("Invalid choice.Please select 1 to 5.")