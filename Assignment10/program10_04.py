def Evenno(n):
    Result = []
      
    for i in range (0,(n//2)+1,1):
           Result.append(2*i)
    return Result


def main():
    Number = int(input("Enter the no please:"))


    Even = Evenno(Number)

    print("Even no form 0 till",Number,"are:",Even)



if __name__=="__main__":
    main()