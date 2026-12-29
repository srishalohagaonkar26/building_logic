def CheckGreater(numbers):
    no1 = numbers[0]
    no2 = numbers[1]
    
    if(no1 > no2):
        print(no1, "Is greater")
    else:
        print(no2, "Is greater")

def main():
    numbers = []    #list
    for i in range(2):
        numbers.append(int(input("Enter 2 numbers : ")))
        
    CheckGreater(numbers)

if __name__ == "__main__":
    main()