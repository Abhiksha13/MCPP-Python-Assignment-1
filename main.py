import mymath

while True:
    print('\n-----MY MATH MODULE------')
    print("1.Find Fatorial")
    print("2.Check Prime number")
    print("3.Reverse a number")
    print("4.Exit")

    choice=input("Enter your choice(1_4):")

    if choice=="1":
        number=int(input("Enter the number:"))
        answer=mymath.factorial(number)

        if answer is None:
            print("Factorial is not defined for nagative numbers:")
        else:
            print("Factorial=",answer)
    elif choice=="2": 
        number=int(input("Enter a number:"))
        if mymath.is_prime(number):
            print(number,"is a prime number")
        else:
            print(number,"is not a prime number")
    elif choice=="3":
        number=int(input("Enter a number:"))
        print("Reversed number =",mymath.reverse_number(number))
    elif choice=="4":
        print("Program ended.")
        break
    else:
        print("Invalid choice.Please try again.")