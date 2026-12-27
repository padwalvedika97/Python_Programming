from functools import reduce

Addition = lambda A ,B :  A + B

def main():

    Data = [1,2,3,4,5,6,7,8,9]

    rData = reduce(Addition,Data)

    print(rData)


if __name__ == "__main__":
    main()