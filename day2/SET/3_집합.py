a = {1, 2, 3}
b = {3, 4, 5}
print("합집합:", sorted(a | b)) # 1 2 3 4 5
print("교집합:", sorted(a & b)) # 3
print("A-B:", sorted(a - b)) # 1 2
print("B-A:", sorted(b - a)) # 4 5
print("대칭차집합:", sorted(a ^ b)) # 1 2 4 5 (교집합 아닌 애들)