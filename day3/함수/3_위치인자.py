# 위치, 키워드 인자

def profile(name, age):
    print(f"{name}: {age}세")

profile("홍길동", 30)

# 인자의 순서가 다르더라도 명시하면 호출 가능
profile(age=25, name="김철수")
# profile(age=35, "박영희") <- 이건 안됨.
profile("박영희", age=35) #<- 이건 됨.


def greet(name, message="안녕하세요"): # message 디폴트값 설정
    print(f"{name}님, {message}!")

greet("김철수")
greet("홍길동", "음하하")
