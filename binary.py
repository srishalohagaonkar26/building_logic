def binary(no):
    temp = 0
    while no > 0:  
        digit = no % 10
        temp = (temp * 10) + digit
        if temp % 2 == 0:
            print(0)
        if temp % 2 == 1:
            print(1)
        no = no // 10

def main():
        number = (int(input("Enter a number : ")))
        
        cu = binary(number)
        
if __name__ == "__main__":
    main()