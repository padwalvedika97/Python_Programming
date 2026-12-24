def CheckDiv(No):

    if((No % 3 == 0) and (No % 5 == 0)):
        print("Divisible by 3 and 5")
    elif(No % 3 == 0):
        print("only Divisible by 3")
    elif(No % 5 == 0):
        print("only Divisible by 5 ")  
    else:
        print("Not Divisible by 3 or 5")      

def main():
    A = int(input("Enter a Number :"))

    CheckDiv(A)
    

if __name__ == "__main__":
    main()
    