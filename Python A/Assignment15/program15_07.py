String  = lambda S : len(S)>5



def main ():
   
    Data = ("sarita","shrikrishna","shilpak","sujata","sharang","shoba","raj")

    Fdata = list(filter(String,Data))
    print("Filtered data is :",Fdata)



if __name__=="__main__":
    main()