def DisplayTable(No):
    for i in range(1,11):
        print(No*i, end= "")

def main():
    print("Enter a Number : ")
    A = int(input())

    DisplayTable(A)

if __name__ == "__main__":
    main()