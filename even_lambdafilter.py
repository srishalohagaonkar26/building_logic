even = lambda No1 : True if No1 % 2 == 0 else False

def main():
    Arr = list()
    no1 = int(input("How many nos you want to enter : "))
    
    for i in range(no1):
        value = int(input("Enter the numbers : "))
        Arr.append(value)
    
    ret = list(filter(even, Arr))   #!    kay karaychay, kuthe krychay
    
    print("Even number is : ",ret)
            
if __name__ == "__main__":
    main()