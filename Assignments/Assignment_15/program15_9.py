from functools import reduce

Multiplication = lambda no1 , no2 : no1 * no2

def main():

    Data = [15,14,11,5,30,45,50]

    rData = reduce(Multiplication,Data)

    print(rData)


if __name__ == "__main__":
    main()