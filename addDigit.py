def CountDigits(no):
    temp = 0
    while no > 0:  
        iDigit = no % 10
        temp = temp + iDigit
        no = no // 10
            
    print(temp)

def main():
    No = int(input("Enter a number : "))
    count = CountDigits(No)
    
if __name__ == "__main__":
    main()