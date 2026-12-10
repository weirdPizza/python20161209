import copy

#a = [10, 20]
# # b는 a와 같은 리스트를 가리킵니다.
# b = a
# b[0] = 99
# print(a, b)
# print(a is b)
##copy는 별도의 바깥 리스트를 만듭니다.
# b = a.copy()
# print(a == b)
# print(a is b)
# b[0] = 99
# print(a, b)


# 중요!!!!!!!!!!!!!!!!!!!!!!!!!
original = [10, 20, [1, 2], [3, 4]]
# 얕은 복사: 내부 리스트는 공유합니다.
shallow = original.copy()
# 겉 껍데기만 복사하고 내부 리스트는 복사 안함(내부 리스트는 레퍼런스(주소) 그대로 공유) => 얕은 복사
print(shallow)
shallow[0] = 99
shallow[2][0] = 88
print(original)
# 깊은 복사: 내부 리스트도 독립적으로 복사합니다.
deep = copy.deepcopy(original)
deep[2][1] = 77
# 리스트로 새롭게 만들어서 복사하기 때문에 오리지널이 바뀌지 않음!
print(original)
