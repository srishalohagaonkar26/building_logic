def Cube(No):
    cu = No * No * No
    return cu

def main():
        No = (int(input("Enter a number : ")))
        
        cu = Cube(No)
        print("Cube is : ",cu)
        
if __name__ == "__main__":
    main()