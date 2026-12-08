// Input : 7
//Output : abcdefg
import java.util.*;

class program179
{
    public static void Display(int iNo)
    {
        int iCnt = 0;
        char ch = '\0';

        for(iCnt = 1; ch = 'a' ; iCnt <= iNo ; iCnt++, ch++)
        {
            System.out.print(ch+"\t");
            ch++; 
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