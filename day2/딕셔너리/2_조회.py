student = {"name": "민수", "score": 90}
print(student["name"])
print(student["phone"])

print(student.get("phone")) # 없는 키는 None. get이 안전해 ["키"]로 접근하는 것보다.
print(student.get("phone", "미등록")) # 없는 키의 값은 원하는 기본값
print("score" in student) # 키가 있는지 검사
print("민수" in student.values()) # 값이 있는지 검사


