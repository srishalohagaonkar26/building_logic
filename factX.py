def fact(no):
    temp = 1
    for i in range(1 ,no + 1 ,1):
        temp = temp * i
        
    print(temp)

def main():
    No = int(input("Enter a number : "))
    fact(No)
            
if __name__ == "__main__":
    main()