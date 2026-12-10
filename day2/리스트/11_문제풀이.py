# list = []
# while True : 
#     answer = int(input("1.추가  2.삭제  3.조회  0.종료 : "))
#     if answer == 1 :
#         # 추가
#         product = input("상품명 : ")
#         if product not in answer :
#             list.append(product)
#         else :
#             print("이미 등록된 상품")
#     elif answer == 2 :
#         # 삭제
#         remove_product = input("삭제할 상품 : ")
#         if remove_product in list :
#             # 삭제 가능
#             list.remove(remove_product)  
#         else : 
#             # 삭제 불가
#             print("없는 상품입니다.")
#     elif answer == 3 :
#         # 조회
#         print(list)
#     elif answer == 0:
#         print("종료되었습니다")
#         break
#     else :
#         print("잘못된 입력입니다")



# steps = [4500, 8200, 6100, 10500, 7500, 12000, 3800]
# print("===== 일주일 걸음 수 분석 =====")
# print("평균 걸음 수: ", sum(steps),"보",sep="")
# print(f"평균 걸음 수: {sum(steps)/len(steps):.1f}보")
# print(f"최대 걸음 수: {max(steps)}보")
# print(f"최소 걸음 수: {min(steps)}보")
# day = 0
# for step in steps :
#     if step >= 8000 :
#         day +=1
# print(f"목표 달성 일수: {day}일")



# # 입력받은 전체 숫자를 저장할 리스트
# numbers = []
# # 숫자의 종류에 따라 각각 저장할 리스트
# positive = []
# negative = []
# zero = []
# for i in range(7) :
#     num = int(input(f"{i+1}번째 숫자 : "))
#     if num > 0 : 
#         positive.append(num)
#     elif num < 0 :
#         negative.append(num)
#     else :
#         zero.append(num)
# numbers = positive + negative + zero
# numbers.sort()
# positive.sort()
# negative.sort(reverse=True)

# print("===== 숫자 분류 결과 =====")
# print("전체 숫자 : ",numbers)
# print("양수 :", positive)
# print("양수 개수 :",len(positive),"개",sep="")
# print("음수 :", negative)
# print("음수 개수 :",len(negative),"개",sep="")
# print("0 :", zero)
# print("0의 개수 :",len(zero),"개",sep="")


seats = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
total = 0
while True :
    #seat = list(range(1, len(seats)+1))
    print("좌석 번호 :",end="")
    for i in range(len(seats)) :
        print(i+1,end=" ")
    print()
    print("좌석 상태 :",end="")
    for i in range(len(seats)) :
        print(seats[i],end=" ")
    print()
    reserve = int(input("예약할 좌석 번호(종료: 0): "))
    if 0 < reserve <= len(seats) :
        # 정상
        if seats[reserve-1] !="X" :
            # 예약 가능
            seats[reserve-1]= "X"
            total += 1
            print(f"{reserve}번 좌석이 예약되었습니다.")
        else :
            # 이미 예약된 좌석
            print("이미 예약된 좌석입니다.")
    elif reserve == 0 :
        print("종료되었습니다")
        break
    else : 
        print("잘못된 좌석 번호 입니다.")
print("===== 프로그램 종료 =====")
print(f"총 예약 좌석: {seats.count("X")}석")
print(f"남은 좌석: {seats.count(0)}석")