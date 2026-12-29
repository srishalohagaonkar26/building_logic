def revverseDigits(no):
    temp = 0
    while no > 0:  
        digit = no % 10
        temp = (temp * 10) + digit
        no = no // 10
        
    print(temp)
      
def main():
    No = int(input("Enter a number : "))
    count = revverseDigits(No)
    
if __name__ == "__main__":
    main()