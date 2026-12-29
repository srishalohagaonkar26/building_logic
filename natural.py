def table(No):
    for i in range(No, 0, -1):
        
        print(No + i)

def main():
    No = int(input("Enter a number : "))
    table(No)
    
if __name__ == "__main__":
    main()