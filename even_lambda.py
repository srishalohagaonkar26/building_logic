even = lambda No1 : True if No1 % 2 == 0 else False

def main():
    no1 = int(input("Enter a number : "))
    
    ret = even(no1)
    
    print("Even number is : ",ret)
            
if __name__ == "__main__":
    main()