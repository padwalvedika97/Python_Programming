CheckMaximum = lambda no1 , no2 : (no1 > no2)

def main():

    No1 = int(input("Enter first Number :"))
    No2 = int(input("Enter Second Number"))

    Ans = CheckMaximum(No1,No2)

    if(Ans == True):

        print(No1,"is Maximum")
    
    else:
        print(No2,"is Maximum")

if __name__ == "__main__":
    main()    