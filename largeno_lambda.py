mult = lambda No1, No2, No3 : No1 if (No1 > No2 and No1 > No3) else (No2 if No2 >= No3 else No3)

def main():
    no1 = int(input("Enter 1st number : "))
    no2 = int(input("Enter 2nd number : "))
    no3 = int(input("Enter 3rd number : "))
    
    ret = mult(no1, no2, no3)
    
    print("Largest no is  : ",ret)
            
if __name__ == "__main__":
    main()