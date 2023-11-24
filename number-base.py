print " From\n 1.Binary\n 2.Octal\n 3.Decimal\n 4.Duodecimal\n 5.Hexadecimal\n"
fc=0
sc=0
while fc<=0 or fc>5:
	fc=input()
	if fc<=0 or fc>5:
		print "Enter the choice between 1 and 5"
print "\n To\n 1.Binary\n 2.Octal\n 3.Decimal\n 4.Duodecimal\n 5.Hexadecimal\n"

while sc<=0 or sc>5:
	sc=input()
	if sc<=0 or sc>5:
		print "Enter the choice between 1 and 5"

if fc==1 and sc==3:
	print "Enter the binary number:"
	bn=input()
	dn=0
	i=0
	while bn>0:
		ml=bn%10
		bn=bn/10
		dn=dn+ml*2**i
		i=i+1
	print "Decimal equivalent is:", dn


