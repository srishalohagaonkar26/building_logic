def CountDigits(no):
    sum = 0
    while no > 0:
        temp = no % 10  
        sum = sum + temp
        no = no // 10
            
    print(sum)

def main():
    No = int(input("Enter a number : "))
    count = CountDigits(No)
    
if __name__ == "__main__":
    main()