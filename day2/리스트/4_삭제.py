items = [10, 20, 10, 30]
# # 값 10 중 처음 나오는 것만 삭제합니다.
# items.remove(10) # 20 10 30
# print(items)
# # 마지막 항목을 꺼내면서 삭제합니다.
# removed = items.pop() # 20 10
# print(removed, items) # 30, 20 10
# # 0번 항목을 삭제합니다.
# del items[0] # 10
# print(items)
# # 전체를 비웁니다.
# items.clear() # []
# print(items)

del items[:2] 
print(items)