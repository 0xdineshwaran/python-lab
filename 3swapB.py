def swap(a,b): 
   tmp=a 
   a=b 
   b=tmp 
   print("After swap is",a,b) 
   return 
n1=int(input("Enter first number:")) 
n2=int(input("Enter second number:")) 
print("Before swap is",n1,n2) 
swap(n1, n2) 