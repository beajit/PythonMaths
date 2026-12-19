def adder(*ar):
	sum = ar[0]
	for next in ar[1:]:
		sum =sum + next
	return sum
	
print(adder(2,3))
print(adder("spam","eggs"))
print(adder([1,2,3],[4,5,6]))
