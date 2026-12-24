def oddno(n):
    Result = []
      
    for i in range (1,n,2):
           Result.append(i)
    return Result


def main():
    Number = int(input("Enter the no please:"))


    odd = oddno(Number)

    print("Even no form 1 till",Number,"are:",odd)



if __name__=="__main__":
    main()