def factors(no):
    for i in range(no, 0, -1):
        print(i)

def main():
        number = (int(input("Enter a number : ")))
        
        cu = factors(number)
        
if __name__ == "__main__":
    main()