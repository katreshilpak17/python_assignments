def count(num):
    Result = 0
    Result = len(str(num))
    return Result




def main():
    Value = int(input("Enter a Number please  "))

    Counter = count(Value)

    print("There are",Counter,"digits in the given number.")



if __name__=="__main__":
     main()