def factors(no):
    sum = 0
    
    for i in range(1, no + 1, 1):
        if(no % i == 0):
            sum = sum + i
            
        if(sum == no):
            print("It is a perfect")

def main():
        number = (int(input("Enter a number : ")))
        
        cu = factors(number)
        
if __name__ == "__main__":
    main()