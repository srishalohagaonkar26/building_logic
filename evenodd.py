def evenodd(No):
    if No % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

def main():
    no = int(input("Enter a number : "))
    evenodd(no)
            
if __name__ == "__main__":
    main()