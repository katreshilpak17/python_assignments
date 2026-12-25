def Factor(n):
  Result = []
  for i in range(1,n + 1):
   if n % i==0:
       Result.append(i) 
  return Result
    


def main():

    Value = int(input("Enter the number please :"))

    Fac = Factor(Value)
    print(Fac,"are the factors of the given number")


if __name__=="__main__":
    main()