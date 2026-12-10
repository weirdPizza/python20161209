# x 좌표와 y 좌표를 하나의 묶음으로 저장합니다.
point = (10, 20)
print(point)
print(point[0])  # 첫 번째 좌표
print(point[-1]) # 마지막 좌표
print(len(point)) # 항목 개수
#point[0] = 99 # 튜플에게 수정이란 있을 수 없는 일.

num = (100) #int
# 왜? 사칙연산 우선순위 괄호로 보고.
# 그럼 한 개짜리 튜플은 어떻게 만듦?
num = (100,) # 이렇게. 한 개짜리 튜플은 이렇게 만듦!
print(type(num))

num2 = 100, 200 # 얘도 튜플. 왜냐면 콤마로 구분..
print(type(num2))