/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package pascaltriange;

import java.util.Scanner;

/**
 *
 * @author ajitkumar
 */
public class PascalTriange {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        String space="  ";
        String one="1";
        int count=0;
        int count2=0;
        int count3=0;
        int count4=0;
        int count5=0;
        int count6=0;
        int count7=0;
        int count8=0;
        int count9=0;
        int count10=0;
        int count11=0;
        
        Scanner scan =new Scanner(System.in);
        int rows=scan.nextInt();

        for(int i=1;i<=rows;i++){
            for(int j=i;j<rows;j++)
                System.out.print(space);
            
            System.out.print(one);
            
            if(i>1){
            System.out.print(space+count);
            }
            
            if(i>2)
                System.out.print(space+count2);
            
            if(i>3)
                System.out.print(space+count3);
            
            if(i>4)
                System.out.print(space+count4);
            
            if(i>5){
            System.out.print(space+count5);
            }
            
            if(i>6)
                System.out.print(space+count6);
            
            if(i>7)
                System.out.print(space+count7);
            
            if(i>8)
                System.out.print(space+count8);
            
            if(i>9){
            System.out.print(space+count9);
            }
            
            if(i>10)
                System.out.print(space+count10);
            
            if(i>11)
                System.out.print(space+count11);
            
            if(i>12)
                System.out.print(space+one);
            
            count11=count10+count11;
            count10=count9+count10;
            count9=count8+count9;
            count8=count7+count8;
            count7=count6+count7;
            count6=count5+count6;
            count5=count4+count5;
                                                                                                                        
            count4=count3+count4;
            count3=count2+count3;
            count2=count+count2;
            System.out.println();
            count++;
        }
    
}
    
}