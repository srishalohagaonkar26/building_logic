def maximum(numbers) :
    maxX = numbers[0] 
    for no in numbers :
        if no > maxX:
            maxX = no
        return maxX

def main():
    No = int(input("Enter number of elements : "))
    
    Arr = list()
    
    for i in range(No):
        value = (int(input("Enter the elements : ")))
        Arr.append(value)
        
    Ret = maximum(Arr)
    print(Ret)
    
if __name__ == "__main__":
    main()