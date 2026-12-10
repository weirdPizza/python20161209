required = {"read", "write"}
user_permissions = {"read", "write", "delete"}
print(required <= user_permissions) # '<=' 부분집합 (크다 작다 개념 아님) 
print(user_permissions >= required) # '>=' 상위집합 

# 리스트의 중복을 제거합니다. 중요!!!!!!!!!!!!
values = [3, 1, 3, 2, 1]
print(set(values))