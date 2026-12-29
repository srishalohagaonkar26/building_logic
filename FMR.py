def myFilter():
    
    count = int(input("Enter how many elements you want to enter : "))
      
    number = list()     #kapdi pishvi
        
    for i in range(count):
        value = (int(input("Enter the list : ")))       #took the vegetable
        number.append(value)    #drop it 1 by 1 in the kapdi pishvi
    
    print("The list of no is : ",number)
    
    even = list()
    
    for item in number :
        if(item % 2 == 0):
            even.append(item)    #item(even no) append kele even named pishvi mdhe
        
    print("The list of even no is : ")

    return even

def myMap(data):
    
    print("After mapping the elements are : ")
    
    ans = list()
    
    for mapx in data :
        mapx = mapx + 1
        ans.append(mapx)
        
    return ans

def myReduce(info):
    
    total = 0
    
    print("The reduced output as addition is : ")
    
    for reducex in info:
        total = total + reducex
        
    return total

def main():
    filtered = myFilter()
    print(filtered)
    mapped = myMap(filtered)
    print(mapped)
    reduced = myReduce(mapped)
    print(reduced)

if __name__ == "__main__":
    main()
    
    
    #!
    #~
    #*
    #&
    #^
    #?
    #todo