tags = {"Python", "Java"}
tags.add("Python") # 이미 있으므로 변화 없음
tags.add("Node.js")
tags.update(["SQL", "HTML"])
print(sorted(tags))

tags.remove("Java") # 있는 원소 삭제
# remove는 확실이 해당 값이 있을 때 삭제 가능

tags.discard("CSS") # 없어도 오류 없음
# discard는 참 마음이 넓음.
tags.discard("HTML")
print(tags)