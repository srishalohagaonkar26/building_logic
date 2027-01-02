def starx(no):
    for i in range(no):
        for j in range(no):
            print("*", end = " ")
        
        print()

def main():
    No = int(input("Enter a number : "))
    starx(No)
            
if __name__ == "__main__":
    main()