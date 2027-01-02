def addition(numbers) : 
    Ans = 0
    for no in numbers:
        Ans = Ans + no
    
    return Ans

def main():
    No = int(input("Enter number of elements : "))
    
    Arr = list()
    
    for i in range(No):
        value = (int(input("Enter the elements : ")))
        Arr.append(value)
        
    Ret = addition(Arr)
    print(Ret)
    
if __name__ == "__main__":
    main()