text = "banana"
# na가 처음 등장하는 위치는 2입니다.
print(text.find("na"))
print(text.index("na"))
print(text.find("z")) # z 없어서 -1 리턴(오류 없음)
# print(text.index("z")) # z 없어서 오류 발생

if text.find("z") == -1 :
    # -1리턴은 존재하지 않음
    print("해당 문자 없음")

if text.find("b") : # b는 0 인덱스에 있어서 0(false) 리턴해서 해당 조건문 이상해짐
    print("있다")
else : 
    print("없다")

if "b" in text : # 이런 식으로 처리 해야겠죠?
    print("있다") 



text = "사과 사과 바나나"
print(text.replace("사과", "포도", 1))



# 공백이 여러 개 있어도 기본 split은 단어만 꺼냅니다.
print("  red   blue  ".split())
# 쉼표가 연속되면 빈 문자열도 결과에 들어갑니다.
print("a,,b".split(","))
# 최대 한 번만 나눕니다.
print("a:b:c".split(":", 1)) # ['a', 'b:c']