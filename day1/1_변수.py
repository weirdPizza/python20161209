age = 20
name = "홍길동"
print(age)
# print(name+15)

user_name = "김철수"
user_age = 30
print(user_name, user_age)

print(type(user_name)) #<class 'str'>
print(type(20).__name__) #int

print(type(True))
print(type(None)) # null 대신 None을 씀
# <class 'bool'>
# <class 'NoneType'>

# 10/2 = 5.0 파이썬은 기본적으로 float 반환
print(11//3) # 이래야 내림 정수 반환

# 파이썬은 char형이 없기 때문에 작은 따옴표 String에도 수용
print('I\'m a student')
print("I'm a student")

message = """안녕하세요
반가워요
잘 있어요
다시 만나요"""
print(message)

print("*\n"*3)
print(len(message))
print(message[4])
print("phthon"[-1])

name = "홍길동"
age = 20
print(f"제 이름은 {name}이고 나이는 {age}살입니다.")
print(f"내년에는 {age+1}살입니다.")

# None(null)인지 확인 ㄱㄴ
# 변수 is None
print(name is None)

# print("가격 : "+ 5000) 문자 더하기 숫자 -> 에러
print("가격 : "+str(5000)) # 문자 + 문자 -> 연결

# input()은 무조건 문자열! 반환
age_text = input("나이를 입력하세요 : ")
age = int(age_text)
print(f"내년 나이 : {age+1}")

