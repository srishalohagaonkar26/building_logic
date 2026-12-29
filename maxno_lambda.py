maxno = lambda No1, No2 : No1 if No1 > No2 else No2

def main():
    no1 = int(input("Enter 1st number : "))
    no2 = int(input("Enter 2nd number : "))
    
    ret = maxno(no1, no2)
    
    print("Maximum number is : ",ret)
            
if __name__ == "__main__":
    main()