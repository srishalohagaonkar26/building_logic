mult = lambda No1, No2 : No1 * No2

def main():
    no1 = int(input("Enter 1st number : "))
    no2 = int(input("Enter 2nd number : "))
    
    ret = mult(no1, no2)
    
    print("Multiplication of no is  : ",ret)
            
if __name__ == "__main__":
    main()