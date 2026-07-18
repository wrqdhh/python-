'''
try:
    total_price = float(input("please enter the total price: "))
    number = int(input("please enter the number: "))
    
    if number <= 0:
        print("Error: Number must be greater than 0")
    else:
        price = total_price / number
        print(f"price={price:.2f}")
        
except ValueError:
    print("Error: Please enter valid numbers")
    '''
'''
total=0
i=1
while i<101:
     total+=i
     i+=1
print("the sum is:",total)
'''
'''
import random

target = random.randint(1, 100)
guess = 0
count = 0

while guess != target:
    guess = int(input("猜一个1~100的数字："))
    count += 1
    if guess > target:
        print("大了")
    elif guess < target:
        print("小了")
    else:
        print(f"恭喜！猜对了，共猜了{count}次")
        '''

'''
import random
target = random.randint(1, 100)
count = 0

while True:  # Infinite loop
    guess = int(input("猜一个1~100的数字："))
    count += 1
    if guess > target:
        print("大了")
    elif guess < target:
        print("小了")
    else:
        print(f"恭喜！猜对了，共猜了{count}次")
        break  # Exit the loop when correct
'''
'''
n = int(input("请输入一个奇数："))
mid = n // 2

# 上半部分（含中间行）
i = 0
while i <= mid:
    spaces = mid - i
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)
    i += 1

# 下半部分
i = mid - 1
while i >= 0:
    spaces = mid - i
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)
    i -= 1
'''
'''
    # 逆向推导：第10天早上剩1个
peach = 1
day = 9  # 从第9天开始往前推

while day >= 1:
    # 前一天的数量 = (当天数量 + 1) * 2
    peach = (peach + 1) * 2
    day -= 1

print("第一天共摘了", peach, "个桃子")  # 1534
'''
'''
n=4
i=1
while i<=4:
    space=n-i
    stars=2*i-1
    print(" " * space + "*" * stars)
    i+=1
'''

n = int(input("请输入行数："))
row = 1

while row <= n:
    # 打印空格
    space = 1
    while space <= n - row:
        print(" ", end="")
        space += 1
    
    # 打印递增数字（1 到 row）
    col = 1
    while col <= row:
        print(col, end="")
        col += 1
    
    # 打印递减数字（row-1 到 1）
    col = row - 1
    while col >= 1:
        print(col, end="")
        col -= 1
    
    print()  # 换行
    row += 1
