# numbers = [10, 20, 30, 40, 50]
# # 인덱스 1, 2, 3을 가져옵니다. 4번은 제외합니다.
# print(numbers[1:4]) #20 30 40
# print(numbers[:3]) # 10 20 30
# print(numbers[2:]) #30 40 50
# # 처음부터 끝까지 두 칸씩 이동합니다.
# print(numbers[::2]) # 10 30 50
# # 뒤에서 앞으로 한 칸씩 이동합니다.
# print(numbers[::-1])
# print(numbers[1:100]) # 이렇게 어마무시한 인덱스인 경우, 슬라이싱은 가능. 그냥 끝까지 하겠다란 의미 == [1:]
# # print(numbers[100]) 하지만 이건 오류.
# print(numbers)

numbers = [10, 20, 30, 40, 50]
copy1 = numbers
copy1[0] = 99
print(numbers)
# 같은 주소를 가리키게 됨. 주소복사. 하나 수정하면 다 변경됨.(콜바이레퍼런스)
#========
copy2 = numbers[:]
# 이건 값만 복사하고. copy2와 numbers는 다른 객체.
copy2[1] = 88
print(numbers)
print(copy2)


# 한 번에 여러개 대체 가능
scores = [80, 90, 70]
scores[:2] = [85, 100, 99]
print(scores)
