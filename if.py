'''
number=int(input("please enter a number:"))
if number%2==0:
    print(f"{number} is an even number")
else:
    print(f"{number} is an odd number")
'''

'''
mark=int(input("please enter your mark:"))
if mark<60:
    print("E")
elif mark<70:
    print("D")
elif mark<80:
    print("C")
elif mark<90:
    print("B")
elif mark<100:
    print("A")
else:
    print("invalid")
'''
'''
year=int(input("please enter your year:"))
if year%4==0 and year%10!=100 or year%400==0:
   print(f"{year}is a leap year")
else:
   print(f"{year} is not a leap year")
'''

'''
number=int(input("please enter a number:"))
if 100<=number<=999:
    print("year")
a=number//100
b=(number//10)%10
c=number%10
if a**3+b**3+c**3==number:
    print(f"{number} is an armstrong number")
else:
    print(f"{number} is not an armstrong number")
'''

num1=int(input("please enter the first num:"))
num2=int(input("please enter the second number:"))
op=input("please enter the op:")

if op=="+":
   result=num1+num2
elif op=="-": 
   result=num1-num2
elif op=="*":
   result=num1*num2
elif op=="/":
   if num2!=0:
      result=num1/num2
   else: 
      result="invalid"
else:
   result="error input"
print(f"{result}")


   