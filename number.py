def number(no):
    if no == 0:
        print("Zero")
    elif no > 0:
        print("Positive Number")
    else:
        print("Negative Number")

def main():
    No = int(input("Enter a number :"))
    number(No)
            
if __name__ == "__main__":
    main()