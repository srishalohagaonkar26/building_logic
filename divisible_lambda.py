divisible = lambda No1 : True if No1 % 5 == 0 else False

def main():
    no1 = int(input("Enter a number : "))
    
    ret = divisible(no1)
    
    print("Number is divisible by 5 : ",ret)
            
if __name__ == "__main__":
    main()