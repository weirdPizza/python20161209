scores = [55, 80, 95]
# 각 점수가 60점 이상인지 검사합니다.
checks = [score >= 60 for score in scores]
print(checks)

print(any([score >= 60 for score in scores]))
print(all([score >= 60 for score in scores]))

# 빈 데이터의 결과도 기억해 두세요.
print(any([]))
print(all([])) 
# all은 빈값일 때 true라 인식하기 때문에 리스트가 빈값인지를 체크 후 사용해야.

