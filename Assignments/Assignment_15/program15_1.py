Square = lambda no : no**2

def main():

    Data = [1,2,3,4,5]

    mData = list(map(Square,Data))

    print(mData)


if __name__ == "__main__":
    main()