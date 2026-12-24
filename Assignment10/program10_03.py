import math


def factorial(n):
    Result = 1
    Result = math.factorial(n)
    return Result


def main():
    Number = int(input("Enter the number please:"))


    Facto = factorial(Number)
    print("Factorial of ",Number,"is:",Facto)


if __name__=="__main__":
        main()




        #as here the formula for factorial was n = n*(n-1)*(n-2).....*1 but python
        #not supports ... so we imported math