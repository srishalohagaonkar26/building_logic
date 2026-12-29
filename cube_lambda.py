square = lambda No :  No ** 3

def main():
    no = int(input("Enter a number : "))
    ret = square(no)
    
    print("Cube of the number is : ",ret)
            
if __name__ == "__main__":
    main()