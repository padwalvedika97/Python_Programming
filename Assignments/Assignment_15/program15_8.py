CheckDivisible = lambda no : (no % 3 == 0) and (no % 5 == 0)

def main():

    Data = [15,14,11,5,30,45,50]

    fData = list(filter(CheckDivisible,Data))

    print(fData)


if __name__ == "__main__":
    main()