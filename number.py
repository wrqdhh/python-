'''list1 = []
for i in range(1, 100):
    if i % 2 == 0:
        list1.append(i)
    print(list1)'''  
'''list2=[]
for i in range(1,100):
    if i%2!=0:
        list2.append(i)
print(list2)'''
'''list =[]
for i in range (1,50,2):
    list.append(i)
print(list)'''
'''num=int(input("please enter a number:"))
if num%2==0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")'''
'''
age=int(input("please enter your age:"))
if age<=12:
    print("you are a children")
elif age<17:
    print("you are a teenager")
elif age<=59:
    print("you are an adult")
else:
    print("you are an elder")'''

'''
mark=int (input("please enter your mark:"))
if mark>=60:
    print("D")
elif mark>=70:
    print("C")
elif mark>=80:
    print("B")
elif mark>=90 and mark <=100:
    print("A")
else:print("invalid")'''

'''
year=int(input("please enter a year:"))
if year%4==0 and year%100!=0 or year%400==0:
   print(f"{year} is a leap year")
else:
   print(f"{year} is not a leap year")
'''
'''
a=float(input("please enter the first side:"))
b=float(input("please enter the second side:"))
c=float(input("please enter the third side:"))
if a+b>c and b+c>a and a+c>b:
    if a==b==c:
        print("it can be an equilateral triangle")
    elif a==b or b==c or a==c:
        print("it is an isosceles triangle")
    else:
        print("it is a normal triangle")

else:
    print("it can not be an triangle")
'''

'''
water=float(input("please enter the water comsuption:"))
if water<=10:
    fee=water*3
    print(f" the water fee is {fee}$")
elif water>10 and water<=20:
    fee=10*3 +(water-10)*5
    print(f"the water fee is {fee}$")
else:
    fee=10*3+10*5+(water-20)*10
    print(f"the water fee is {fee}$")
'''

'''
username=str(input("please enter your using name:"))
password=str(input("please enter your password:"))

if username=='admin' and password=='123456':
    print("login suscessfully")
else:
    if username!='admin':
        print("username is wrong")
    if password!='123456':
            print("password is wrong")
    print("login failed")
'''

'''
height=float(input("please enter the height in meter:"))
weight=float(input("please enter the weight in kg:"))
bmi=weight/weight**2
if bmi<18.5:
    print("underweight")
elif bmi>=18.5 and bmi<24:
    print("normal weight")
elif bmi>=24 and bmi<28:
    print("overweight")
else:
    print("obese")'''

'''
import random
print("the game start!!")
print("1-rock 2-paper 3-scissors")
player=int(input("please enter your number:"))
computer=random.randint(1,3)
print(f"computer number is {computer}")
print(f"player number is {player}")
if player==computer:
    print("draw")
elif (player==1 and computer==2) or\
     (player==2 and computer==3) or\
     (player==3 and computer==1):
     print("player win")
else:
     print("computer win")
'''
'''     
distance=float(input("please enter the distances"))
if distance<=3:
    fee=10
elif distance>3 and distance<=10:
    fee=10+distance*2
else:
    fee=10+10*2+(distance-10)*3
    print(f"the taxi fee is {fee}$")
'''

'''
day=int(input("please enter the number of days:"))
if day==1:
    print("Monday")
elif day==2:
    print("Tuesday")
elif day==3:
    print("Wednesday")
elif day==4:
    print("Thursday")
elif day==5:
    print("Friday")
elif day==6:
    print("Saturday")
elif day==7:
    print("Sunday")
else:
    print("invalid number")
'''

'''
a=float(input("please enter the first number:"))
b=float(input("please enter the second number:"))
c=float(input("please enter the third number:"))
if a>b and a>c:
    print(f"{a} is the largest one")
if b>a and b>c:
    print(f"{b} is the largest one")
if c>a and c>b:
    print(f"{c} is the largest number")
if a==b and b==c:
    print("the three are identical")
'''
'''
import math
a=float(input("please enter the first number:"))
b=float(input("please enter the second number:"))
c=float(input("please enter the third number:"))
max_num=max(a,b,c)
min_num=min(a,b,c)
if a==b and b==c:
    print("the three are identical")

print(f"the largest number is {max_num}")
print(f"the smallest number is {min_num}")
'''
