names = ["민수", "지우"]
scores = [80, 90, 100]

for name, score in zip(names, scores) : 
    # zip으로 묶은 리스트 크기가 서로 다를 경우, 작은 쪽만큼만
    print(name, score)

for i, name in enumerate(names, start=1) : 
    print(f"{i}번째 : {name}")