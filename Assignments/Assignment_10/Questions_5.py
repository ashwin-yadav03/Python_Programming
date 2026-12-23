def DisplayOdd(No):
    for i in range(3 , No + 1, 2):
        print(i,end=" ")
    
def main():
    print("Enter a Number : ")
    A = int(input())

    DisplayOdd(A)
    
if __name__ == "__main__":
    main()