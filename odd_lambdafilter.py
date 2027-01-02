odd = lambda No1 : False if No1 % 2 == 0 else True

def main():
    Arr = list()
    no1 = int(input("How many nos you want to enter : "))
    
    for i in range(no1):
        value = int(input("Enter the numbers : "))
        Arr.append(value)
    
    ret = list(filter(odd, Arr))   #!    kay karaychay, kuthe krychay
    
    print("Odd number is : ",ret)
            
if __name__ == "__main__":
    main()