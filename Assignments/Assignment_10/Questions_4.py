def DisplayEven(No):
    for i in range(2 , No + 1, 2):
        print(i,end=" ")
    
def main():
    print("Enter a Number : ")
    A = int(input())

    DisplayEven(A)
    
if __name__ == "__main__":
    main()