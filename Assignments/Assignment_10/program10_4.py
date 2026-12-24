def EvenNumbers(No):

    for i in range(0,No+1,1):
        if(i % 2 == 0):
            print(i)

    

def main():
    A = int(input("Enter a Number : "))

    EvenNumbers(A)
   

if __name__ == "__main__":
    main()