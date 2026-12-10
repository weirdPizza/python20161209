a = (3, 7)
x, y = a
print(x, y)

d = {"name": "철수"}
phone = d.get("phone", "미등록")
print(phone)

list = [3, 2, 3, 1, 2]
print(set(list))

a = {1,2,3}
b={2,3,4}
print(a&b)

counts = {}
for ch in "banana" :
    counts[ch] = counts.get(ch, 0) +1
print(counts)