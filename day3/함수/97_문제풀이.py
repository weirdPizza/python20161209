def calculate_order(name, *args) :
    #손님 이름, 주문 개수, 총 주문 금액,
    #  할인 금액, 최종 결제 금액
    
    total = sum(args)
    cnt = len(args)

    if total < 30000 :
        sale = 0
    elif total < 50000 : 
        sale = int(total * 0.05)
    else : 
        sale = total // 10 

    print(f"손님 이름 : {name}")
    print(f"주문 개수: : {cnt}개")
    print(f"총 주문 금액 : {total:,}원")
    print(f"할인 금액 : {sale:,}원")
    print(f"최종 결제 금액 : {total-sale:,}원")
    print()


print("===== 주문 내역 =====")
calculate_order("민수", 8000, 12000)
calculate_order("지영", 15000, 9000, 18000)
calculate_order("수빈", 7000)
calculate_order("현우", 12000, 15000, 8000, 20000)