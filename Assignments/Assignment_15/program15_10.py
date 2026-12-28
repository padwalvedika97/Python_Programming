Count_Even = lambda no :  (no % 2 == 0) 

def main():


    Data = []

    No = int(input("Eneter the Number of Elements you want to check : "))
    print("Enter elements :")

    for i in range(No):

        A = int(input())
        Data.append(A)

    fData = list(filter(Count_Even,Data))

    print(fData)
    print(f"Count of Even Elements :{len(fData)}")


if __name__ == "__main__":
    main()