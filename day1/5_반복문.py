for i in range(3) :
    print("안녕하세요", i)

# 문자열에서 문자를 하나씩 꺼냄
# for ch in "Python" :
#     print(ch, end=" ")

# list = [1,3,5,6,4,8,9]
# #전체합과 평균구하기
# sum = 0
# avg = 0
# max_num = list[0]
# for num in list :
#     sum += num
#     if max_num < num :
#         max_num = num
# avg = sum // len(list)
# print("전체 합 : ",sum)
# print("평균 : ",avg)
# print("큰 값: ",max_num)
# # 맥스 함수가 존재함
# print("큰 값 : ",max(list))

# 구구단
# for i in range(2,10) :
#     print("="*5,i,"단","="*5,sep="")
#     for j in range(1,10) :
#         print(i,"*",j,"=",i*j)

i=1
while i<=3 :
    print(i)
    i+=1

# while True :
#     command = input("입력 : ")
#     if command == "종료" :
#         break
#     print("입력한 내용 : ",command)

for index, name in enumerate(["사과", "바나나", "포도"], start=1) :
    print(index, name)

#양의 정수 n의 팩토리얼 구하기
a = int(input("숫자 입력 : "))
b = 1
for num in range(1,a+1) :
    b *= num
print(b)
    
