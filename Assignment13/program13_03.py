def PerfectNo(No):
    Result = 0
    for i in range(1, No):
        if No % i == 0:
            Result = Result + i

    if Result == No:
        return True
    else:
        return False

def main():
    Number =  int(input("Enter the number "))

    Perfect = PerfectNo(Number)
    if(Perfect):
        print(Perfect,"is a perfect number")
    else:
        print("It is not a perfect number")

   

if __name__=="__main__":
    main()


