matrix = [[10, 20, 30], [40, 50, 60]]
# 첫 번째 행 전체와 두 번째 행의 세 번째 값을 꺼냅니다.
print(matrix[0]) # 10 20 30
print(matrix[1][2]) # 60

for row in matrix : 
    for value in row :
        print(value, end =" ")
    print()


# 잘못된 초기화: 같은 행 리스트를 세 번 참조합니다.
a = [[0] * 3] * 3
# 같은 객체를 리스트 세 개가 다 가리키는 중. 그래서 수정 하나 하면 3개가 다 바뀜.
a[0][0] = 1 # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
print(a)
# 올바른 초기화: 반복마다 별도의 행 리스트를 만듭니다.
b = []
for i in range(3):
    b.append([0] * 3)
b[0][0] = 1
print(b)