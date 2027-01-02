#   *   *   *   *   *
#   *   *   *   *
#   *   *   *
#   *   *
#   *

def starx(no):
    for i in range(no, 0, -1):
        for j in range(1, i + 1):
            print("*", end = " ")
    
        print()

def main():
    No = int(input("Enter a number : "))
    starx(No)
            
if __name__ == "__main__":
    main()