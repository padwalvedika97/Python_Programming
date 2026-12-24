def Sum_NaturalNumbers(No):

    Sum = 0

    for i in range (1,No+1,1):
        Sum = Sum + i

    return Sum

def main():
    A = int(input("Enter a Number : "))

    Result = Sum_NaturalNumbers(A)
    print("Sum of Natural Numbers is ",Result) 

if __name__ == "__main__":
    main()