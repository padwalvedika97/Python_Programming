def Multiplication_Table(No):

    for i in range(1,11,1):
        print(No * i)

def main():
    A = int(input("Enter a Number : "))

    Multiplication_Table(A)

if __name__ == "__main__":
    main()