def div(no):
    if no % 5 == 0:
        print( True)
    else:
        print(False)

def main():
    No = int(input("Enter a number : "))
    div(No)
            
if __name__ == "__main__":
    main()