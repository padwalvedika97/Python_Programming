ChkDivisibleby5 = lambda no : no % 5 == 0

def main():

    No1 = int(input("Enter first Number :"))
   

    Ans = ChkDivisibleby5(No1)

    print(Ans)

if __name__ == "__main__":
    main()    