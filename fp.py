a=int(input("Enter 1st num:"))
b=int(input("Enter 2nd num:"))
op=input("Enter operation:")
if op == '+':
 print("Sum is :", a+b)

elif op == '-':
 print("Diff is :", a-b)

elif op == '*':
 print("Product is :", a*b)

elif op == '/':
     if b== 0:
       print("undefined")
     else:
      print("Division is :", a/b)

else:
 print("Remainder is :", a%b)