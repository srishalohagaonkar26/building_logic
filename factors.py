def factors(no):
    for i in range(1, no + 1, 1):
        if(no % i == 0):
            print(i)

def main():
        number = (int(input("Enter a number : ")))
        
        cu = factors(number)
        
if __name__ == "__main__":
    main()