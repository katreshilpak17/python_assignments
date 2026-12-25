def Vowel(X):
   if X in "aeiou":
      return True
   else:
    return False



def main():
   Alpabet = str(input("Enter the letter please :"))


   Vow = Vowel(Alpabet)
   if Vow:
      print("Given letter is a vowel")
   else:
      print("Given letter is a consonant")


if __name__=="__main__":
   main()