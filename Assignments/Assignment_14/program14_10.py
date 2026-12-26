ChkLargest = lambda no1,no2,no3 : no1 if(no1 > no2) and (no1 > no3)else(no2 if no2 > no3 else no3)


def main():

    No1 = int(input("Enter First Number :"))
    No2 = int(input("Enter Second Number:"))
    No3 = int(input("Enter Third Number :"))
    
    Ans = ChkLargest(No1,No2,No3)

    print(f"Largest Number is {Ans}")
    

if __name__ == "__main__":
    main()    