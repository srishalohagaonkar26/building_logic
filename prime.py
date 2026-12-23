def prime(no):
    if no % no == 0 and no % 1 == 0:
        print("it is prime")
    else:
        print("It isn't prime")
      
def main():
    No = int(input("Enter a number : "))
    count = prime(No)
    
if __name__ == "__main__":
    main()