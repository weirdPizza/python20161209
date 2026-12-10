fruits = ["사과"]
# 맨 뒤에 바나나 한 개를 추가합니다.
fruits.append("바나나")
print(fruits)
# 맨 앞에 포도를 끼워 넣습니다.
fruits.insert(0, "포도")
print(fruits)
# 두 과일을 각각 추가합니다.
fruits.extend(["딸기", "수박"])
# 여러 개를 한 번에 추가 가능
print(fruits)

a = [1, 2]
b = [1, 2]
# append는 리스트 자체를 항목 하나로 넣습니다.
a.append([3, 4])
# [1, 2, [3, 4]] <- 리스트 삽입
# extend는 내부 항목을 각각 넣습니다.
b.extend([3, 4])
# [1,2,3,4] <- extend는 확장이라 리스트의 요소를 꺼내서 집어 넣음.
print(a)
print(b)