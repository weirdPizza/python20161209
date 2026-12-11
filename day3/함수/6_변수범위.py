# message = "함수 밖"

# def show():
#     message = "함수 안"  # 별도의 지역변수를 만듭니다.
#     print("함수 : ",message)

# show()
# print("밖 : ",message)



# tax_rate = 0.1
# def tax(price):
#     # 함수 밖의 값을 읽어서 계산합니다.
#     return price * tax_rate
# print(tax(1000))


# count = 0
# def increase():
#     global count
#     # global 을 쓰는 순간, 함수 바깥의 변수에 의존적이게 됨.
#     # 함수의 특징인 이곳 저곳에서 쓸 수 있단 장점이 사라질 수 있으니.
#     # 권장하진 않지만 아예 안 쓰이는 것도 아니니 잘 사용해라.
#     count += 1

# increase()
# print(count)



# def outer():
#     count = 0
#     def inner():
#         nonlocal count
#         # nonlocal은 내부에서 쓰는 golobal(함수 in 함수를 위한)
#         # nonlocal = global 비슷. 바깥 함수의 count 가리킴
#         count += 1
#     inner()
#     inner()
#     return count

# print(outer())


def add_item(items):
    items.append("포도")  # 기존 리스트 자체를 변경합니다.

fruits = ["사과"]
add_item(fruits)
print(fruits)