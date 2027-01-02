#   *   *   *   *   *
#   *   *   *   *
#   *   *   *
#   *   *
#   *

def starx(no):
    for i in range(1, no + 1):
        for j in range(1, no + 1):
            print(j, end = " ")
        
        print()

def main():
    No = int(input("Enter a number : "))
    starx(No)
            
if __name__ == "__main__":
    main()