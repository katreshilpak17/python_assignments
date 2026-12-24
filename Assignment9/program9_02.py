#def ChkGreater(No1,No2):
#    if(No1>No2):
       # print("Greater No is:",No1)

   # else:
        #(print("Greater No is:",No2))

#ChkGreater(20,25) #without taking input from user

#Accepting From user

def ChkGreater(No1,No2):
    Result = No1>No2 or No1<No2
    return Result

def main():
    Valaue1 = int(input("Enter the First No:"))

    Value2 = int(input("Enter the Second No:"))


    Greater = ChkGreater(Valaue1,Value2)
    print("Greater No is:",Greater)



if __name__=="__main__":
    main()
    













