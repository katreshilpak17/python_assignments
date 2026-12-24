def Divisiblity(No):
  Result = No/3 and No/5
  return Result

def main():
  Value = int(input("Enter the Number please :"))

   
  Ans = Divisiblity(Value)
  print("Number is divisible by 3 and 5",Ans)
 

if __name__=="__main__":
  main()