# greet라는 이름의 함수를 만들어 둡니다.
def greet(name, age):
    # 호출될 때마다 이 문장이 실행됩니다.
    print(f"{name}님 안녕하세요!")
    if age>=19 :
        print("성인임")
    
greet("유나", 20)
# greet()


def add(a, b) :
    return a+b

rs = add(1,5)
print(rs)