def mini(numbers) :
    minX = numbers[0] 
    for no in numbers :
        if no < minX:
            minX = no
        return minX

def main():
    No = int(input("Enter number of elements : "))
    
    Arr = list()
    
    for i in range(No):
        value = (int(input("Enter the elements : ")))
        Arr.append(value)
        
    Ret = mini(Arr)
    print(Ret)
    
if __name__ == "__main__":
    main()