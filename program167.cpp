#include<iostream>
using namespace std;

#pragma pack(1)
class ArrayX
{
    private :
        int *Arr;
        int iSize;

    public :    
        ArrayX(int x = 5)   //parameterised constructor with default arguement      //combination of default and parameterised both
        {
            iSize = x; 
            Arr = new int[iSize];  
        }
        
        ~ArrayX()
        {
            delete []Arr;   
        }
};

int main()
{
   ArrayX *aobj1 = new ArrayX();  //Parameterised constructor
   ArrayX *aobj2 = new ArrayX(15); //Parameterised constructor

   //function call
   
    delete aobj1;
    delete aobj2;

    return 0;
}