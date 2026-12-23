def Factorial(No):
    Fact = 1

    for i in range(1 , No + 1):
        Fact = Fact * i

    print("Factorial is : ",Fact)
    
def main():
    print("Enter a Number : ")
    A = int(input())

    Factorial(A)
if __name__ == "__main__":
    main()