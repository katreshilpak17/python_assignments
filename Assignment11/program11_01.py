def Prime(Num):

    if Num<=1:
      return False  
    
    for i in range(2,Num):
        if Num % i==0:
         return False
    else:
     return True


def main():

    Value = int(input("Enter the number please :"))


    checkprime = Prime(Value)
    print("Boolean Result",checkprime)
    if checkprime==True:
       print("Given number is a  prime no")
    else:
        print("Given number is a non prime")
















if __name__=="__main__":
    main()