// Input : 7
//Output : 1    *   3   *   5   *   7

import java.util.*;

class program176
{
    public static void Display(int iNo)
    {
        int iCnt = 0;

        for(iCnt = 1; iCnt <= iNo ; iCnt++)
        {
            if ((iCnt % 2 ) == 0) 
            {
                System.out.print("*\t");   
            }
            else
            {
                System.out.print(iCnt+"\t");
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