// Input : 7
//Output : A*B*C*D

import java.util.*;

class program184
{
    public static void Display(int iNo)
    {
        int iCnt = 0;
        char ch = '\0';

        for(iCnt = 1, ch = 'A'; iCnt <= iNo ; iCnt++)
        {
             if (iCnt % 2 == 0) 
            {
                System.out.println("*\t");
            }
            else
            {
                System.out.println(ch + "\t");
                ch++;
            }
        }
        System.out.println();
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