def vowel(var):
    if(var == "a" or var == "e" or var == "i" or var == "o" or var == "u"):
        print("It is a vowel")
    else:
        print("Its not a vowel")

def main():
        char = (input("Enter a character : "))
        
        cu = vowel(char)
        
if __name__ == "__main__":
    main()