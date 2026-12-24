def ChkGreater(No1,No2):
    if(No1 > No2):
        print(No1,"is Greater")
    else:
        print(No2,"is Greater")    

def main():
    A = int(input("Enter First Number :"))
    B = int(input("Enter Second Number :"))

    ChkGreater(A,B)

if __name__ == "__main__":
    main()
    