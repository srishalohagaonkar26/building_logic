def sum(No1, No2):
    Ans = No1 + No2

    return Ans

def main():
    no1 = int(input("Enter 1st number : "))
    no2 = int(input("Enter 1st number : "))
    
    Ret = sum(no1, no2)
    
    print("Addition is : ",Ret)
            
if __name__ == "__main__":
    main()