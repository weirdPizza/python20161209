text = "10 20 30"
parts = text.split()
print(parts)
#numbers = [int(part) for part in parts]
#print(numbers)

# map (인수1 : 함수, 함수 적용할 객체)
numbers = list(map(int, parts))
print(numbers)