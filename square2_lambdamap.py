square = lambda No :  No * No

def main():
    Arr = list()
    no = int(input("How many numbers you want to enter? "))
    
    for i in range(no):
        value = int(input("Enter the numbers : "))
        Arr.append(value)
        
    ret = list(map(square, Arr))    #!  kay karaychay, kuthe krychay
    
    print("Square of the number is : ",ret)
            
if __name__ == "__main__":
    main()