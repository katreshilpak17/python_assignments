
#print() it is just used to the print the value assinged
#to the variable pointing to the object and displays the output

#return sends back the value from function to caller

def fun():
    no = 10
    print(no)


def square(A):
    return A*A

def main():
    print("Is the No")
    fun()
    Result = square(10)
    print("Square is:",Result)

if __name__=="__main__":
    main()
       
    