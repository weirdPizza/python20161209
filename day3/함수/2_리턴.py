# 파이썬은 2개 이상의 값 리턴 가능
def calculator(a, b) :
    return a+b, a*b

result = calculator(1, 2)
print(result) # 튜플로 묶어서 줌

x, y = calculator(3,2)
print(x, y)