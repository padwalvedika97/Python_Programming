def Factorial(No):

    Fact = 1

    for i in range(1,No+1,1):
        Fact = Fact * i

    return Fact    

def main():
    A = int(input("Enter a Number : "))

    Result = Factorial(A)
    print(Result)

if __name__ == "__main__":
    main()