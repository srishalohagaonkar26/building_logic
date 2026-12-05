// Input : 7
//Output : 1    *   2   *   3   *   4

import java.util.*;

class program177
{
    public static void Display(int iNo)
    {
        int iCnt = 0;
        int iCount = 0;

        for(iCnt = 1; iCount = 1;  iCnt <= iNo ; iCnt++)
        {
            if ((iCnt % 2 ) == 0) 
            {
                System.out.print("*\t");   
            }
            else
            {
                System.out.println(iCount);
                iCount++;
            }
        }
        System.out.println();   //line mdhe phije mhnun
    }
    public static void main(String[] args) 
    {
        Scanner sobj = new Scanner(System.in);
        int iValue = 0;         //user kdun input ghenya sathi vcha variable

        System.out.println("Enter the number of elements : ");
        iValue = sobj.nextInt();    //user kadun input ala

        Display(iValue);    //function cha call mhnun varti ststic lihila
    }
}