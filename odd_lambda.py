odd = lambda No1 : False if No1 % 2 == 0 else True

def main():
    no1 = int(input("Enter a number : "))
    
    ret = odd(no1)
    
    print("Odd number is : ",ret)
            
if __name__ == "__main__":
    main()