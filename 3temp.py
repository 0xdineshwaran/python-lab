print("1. CELSIUS TO FAHRENHEIT") 
print("2. FAHRENHEIT TO CELSIUS") 
opt=int(input("Enter a option:")) 
if(opt==1): 
   temp=int(input("Enter a temperature:")) 
   res=(temp*9/5)+32 
   print("FAHRENHEIT:",res) 
elif(opt==2): 
    temp=int(input("Enter a temperature:")) 
    res=(temp-32)*5/9 
    print("CELSIUS:",res) 
else: 
     print("INVALID OPTION")