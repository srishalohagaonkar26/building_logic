def binary(no):
    if no >= 75:
        print("Grade : Distinction")
    elif no >= 60:
        print("Grade : First Class")
    elif no >= 50:
        print("Grade : Second Class")
    else:
        print("Grade : FAIL ")

def main():
        marks = (int(input("Enter your marks : ")))
        
        cu = binary(marks)
        
if __name__ == "__main__":
    main()