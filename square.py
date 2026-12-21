def Square(No):
    sq = No * No
    return sq

def main():
        No = (int(input("Enter a number : ")))
        
        sq = Square(No)
        print("Square is : ",sq)
        
if __name__ == "__main__":
    main()