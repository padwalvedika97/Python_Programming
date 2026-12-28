from functools import reduce

Minimum = lambda A ,B :  A if (A < B) else B

def main():

    Data = [1,2,3,4,5,6,7,8,9]

    rData = reduce(Minimum,Data)

    print(rData)


if __name__ == "__main__":
    main()