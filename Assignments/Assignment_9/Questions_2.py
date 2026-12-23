def chkGreater(no1,no2):
    if no1 > no2:
        print(no1 ,"is Greater ")
    else:
        print(no2 ,"is Greater ")

def main():
    print("Enter two Number : ")
    a = int(input())
    b = int(input())

    chkGreater(a,b)

if __name__ == "__main__":
    main()