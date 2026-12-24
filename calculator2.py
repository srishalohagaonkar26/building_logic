def factors(no1, no2):

    Ans = no1 + no2
    print("Addition is : ",Ans)

    Ans = no1 - no2
    print("Subtraction is : ",Ans)

    Ans = no1 * no2
    print("Multiplication is : ",Ans)

    Ans = no1 / no2
    print("Division is : ",Ans)

def main():
        number1 = (int(input("Enter 1st number : ")))
        number2 = (int(input("Enter 2nd number : ")))
        
        cu = factors(number1, number2)
        
if __name__ == "__main__":
    main()