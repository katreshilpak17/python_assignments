Checkodd = lambda No : No%2==1


def main():
    Value = int(input("Enter the number please"))

    Odd = Checkodd(Value)
    if(Odd):
        print("True")
    else:
        print("False")


if __name__=="__main__":
    main()