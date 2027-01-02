#   1   
#   1   2   
#   1   2   3   
#   1   2   3   4
#   1   2   3   4   5

def starx(no):
    for i in range(1, no + 1):
        for j in range(1, i + 1):
            print(j, end = " ")
    
        print()

def main():
    No = int(input("Enter a number : "))
    starx(No)
            
if __name__ == "__main__":
    main()