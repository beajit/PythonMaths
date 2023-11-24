def fahrenheit(celsius):
	fahr=(9.0/5.0)*celsius + 32
	return fahr

temp_c=input('Enter celsius:')
print "\nCelsius | Fahrenheit \n"
temp_f=fahrenheit(temp_c)
#print temp_c, " | %.1f\n" % temp_f
print temp_c, " | " , temp_f
