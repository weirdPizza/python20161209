text = "hELLO python"
# 모든 글자를 대문자 또는 소문자로 바꿉니다.
print(text.upper())
print(text.lower())
# 첫 글자를 대문자로, 나머지를 소문자로 바꿉니다.
print(text.capitalize())

# 단어마다 첫 글자를 대문자로 바꿉니다.
print(text.title())

# 원본은 그대로입니다.
print(text) 


text = "  hello world  "
# 앞 뒤 공백 제거
print(repr(text.strip()))
# 양쪽 원하는 문자 제거
print("***공지***".strip("*"))



# 접두사와 접미사가 정확히 일치할 때만 제거합니다.
print("ID-100".removeprefix("ID-"))
print("report.txt".removesuffix(".txt"))


