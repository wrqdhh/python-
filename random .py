'''
import random
number=random.randint(10,20)
print(number)
'''

'''
import random
fruits=['qpple','banana','cherry','date']
choice=random.choice(fruits)
print(choice)
'''
'''
import random
num=[1,2,3,4,5]
random.shuffle(num)
print(num)
'''

'''
import random
rand_floats = [random.random() for _ in range(6)]  # ← for 和 _ 之间有空格
print(rand_floats)
'''


import random
sample_num=random.sample(range(1,101),10)
print(sample_num)