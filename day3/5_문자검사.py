# digit = 숫자
# print("123".isdigit())
# print("-123".isdigit()) 
# print("12.5".isdigit()) 

# decimal = 10진수
#print("123".isdecimal())

# isdigit, isdecimal 모두 똑같은 거 아니야? 하지만 다름.
# print("⑧".isdigit()) # t -> digit은 참 선량한 아이야.
# print("⑧".isdecimal()) # f

print("한글".isalpha()) # t
print("abc123".isalnum()) # t