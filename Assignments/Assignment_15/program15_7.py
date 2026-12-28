Long_String = lambda no : len(no) > 5 

def main():

    Data = ['a','avgsv','hdhwwdd','dhwdghu','ddn']

    fData = list(filter(Long_String,Data))

    print(fData)


if __name__ == "__main__":
    main()