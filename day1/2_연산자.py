score = 85
print(score>=0 and score<=100)
# 파이썬은 연속 비교 문법을 제공해줌
print(0<= score <=100)


message = "Hello Python"
# 문자열 안에 해당 글자들이 연속해서 들어 있는지 확인합니다.
print("Python" in message) # t
print("python" in message) # f
print("Java" not in message) # t
# 여러 이름을 모아 둔 리스트입니다.
users = ["홍길동", "김철수", "이영희"]
print("김철수" in users)
print("박민수" not in users)


# 내용은 같지만 별도로 만든 두 리스트입니다.
a = [1, 2]
b = [1, 2]
z = [2,1]
# c는 a가 가리키는 바로 그 리스트를 가리킵니다.
c = a
# a가 가진 주소, c에 들어감
print(a == b) # t
print(a == z) # f 순서도 비교할까? 순서도 비교함.
# == 은 안에 있는 값이 똑같은지 아닌지를 판별
print(a is b) # f
# is 같은 객체냐 다른 객체냐 비교할 때 
print(a is c) # t