##########################################################
#Create a chart of fahrenheit to celsius conversions from 0 to 100 degrees.
#Author:  Cody Jackson
#Date:  4/10/06
##########################################################

def fahrenheit(celsius):
    """Converts celsius temperature to fahrenheit"""
    
    fahr = (9.0/5.0)*celsius + 32
    return fahr

#---Create table
print "Celsius | Fahrenheit\n"  #header

for temp_c in range (0, 101):
    temp_f = fahrenheit(temp_c)
    print temp_c, " | %.1f\n" % temp_f