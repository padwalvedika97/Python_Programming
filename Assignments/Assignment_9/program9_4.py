def Cube(No):
    return (No * No * No)

def main():
    A = int(input("Enter a Number :"))

    Result = 0

    Result = Cube(A)

    print(Result)


if __name__ == "__main__":
    main()