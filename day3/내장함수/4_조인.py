words = ["Python", "is", "fun"]
# 단어 세 개를 공백으로 연결합니다.
print(" ".join(words))

print("/".join(["2026","12","06"]))

# 정수는 먼저 문자열로 바꿉니다.
numbers = [10, 20, 30]
texts = [str(n) for n in numbers] # 굳이 컴프리헨션 적용 이유는 int를 .join()할 수 없으니까. str로 다 변환.
print(", ".join(texts)) # 문자 함수인 것을 잊지 말기!

filename = "photo.JPG"
# 확장자를 소문자로 통일한 뒤 확인합니다.
if filename.lower().endswith(".jpg"):
    print("JPG 이미지입니다.")

# 여러 확장자 중 하나인지 튜플로 검사할 수 있습니다.
print(filename.lower().endswith((".jpg", ".png")))
