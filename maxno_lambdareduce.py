from functools import reduce

maxno = lambda No1, No2 : No1 if No1 > No2 else No2

def main():
    Arr = list()
    no1 = int(input("How many nos you want to enter : "))
    
    for i in range(no1):
        value = int(input("Enter the numbers : "))
        Arr.append(value)
    
    ret = reduce(maxno, Arr)   #!    kay karaychay, kuthe krychay
    
    print("Addition of numbers is : ",ret)
            
if __name__ == "__main__":
    main()