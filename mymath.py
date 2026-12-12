def factorial(n):
    if n<0:
        return None
    result=1
    for i in range(2,n+1):
        result=result*i
    return result

def is_prime(n):
    if n<2:
        return False

    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            return False
    return True

def reverse_number(n):
    sign=-1 if n<0 else 1
    n=abs(n)
    reverse=0

    while n>0:
        digit=n%10
        reverse=reverse*10+digit
        n=n//10
    return sign*reverse
