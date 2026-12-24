def Fact(No):
    for i in range(No, 0, -1):
        Ans = Ans * i
        
    return Ans

def main():
    No = int(input("Enter a number : "))
    ret = Fact(No)
    
if __name__ == "__main__":
    main()