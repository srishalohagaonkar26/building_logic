divisible = lambda No1 : True if No1 % 5 == 0 and No1 % 3 == 0 else False

def main():
    Arr = list()
    no1 = int(input("How many nos you want to enter : "))
    
    for i in range(no1):
        value = int(input("Enter the numbers : "))
        Arr.append(value)
    
    ret = list(filter(divisible, Arr))   #!    kay karaychay, kuthe krychay
    
    print("Numbers divisible by 3 and 5 : ",ret)
            
if __name__ == "__main__":
    main()