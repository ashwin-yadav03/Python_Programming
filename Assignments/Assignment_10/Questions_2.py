def SumNatural(No):
    Sum = 0

    for i in range(1 , No + 1):
        Sum = Sum + i

    print("Sum is : ",Sum)
    
def main():

    print("Enter a Number : ")
    A = int(input())

    SumNatural(A)
if __name__ == "__main__":
    main()