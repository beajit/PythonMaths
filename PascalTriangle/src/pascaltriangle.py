# To change this license header, choose License Headers in Project Properties.
# To change this template file, choose Tools | Templates
# and open the template in the editor.
space=" "
one="1"
rows=input('Enter the no. of rows ')

for i in range(1, rows+1):
            if i==1:
                for j in range(0,rows-1):
                    print space
                print one
                for j in range(0,rows-1):
                    print space
            else:
                print one,space,one
              
      