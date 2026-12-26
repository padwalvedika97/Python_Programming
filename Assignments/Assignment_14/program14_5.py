CheckEven = lambda no: (no % 2 == 0)

def main():

    No = int(input("Enter first Number :"))
   
    Ans = CheckEven(No)

    if(Ans == True):
        print("Number is Even")

    else:
        print("Number is Odd")    
    

if __name__ == "__main__":
    main()    