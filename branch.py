'''
def calculate_y(x):
    match x:
        case _ if x>1:
          return 3*x-5
        case _ if -1<=x<=1:
          return x+2
        case _ if x<1:
          return 5*x+3
x = int(input("please enter the num"))
result = calculate_y(x)
print(f"y(x)={result} ")
'''
