names = "키보드,마우스,모니터,스피커"
prices = "35000,15000,180000,25000"
quantities = "2,3,1,2"


name_list = names.split(",")
price_list = list(map(int,prices.split(",")))
quantitie_list = list(map(int,quantities.split(",")))

print("===== 상품 주문 내역 =====")
count = 1

total_quantitie = sum(quantitie_list)
total_price = 0
max_name = name_list[0]
max_price = price_list[0]

for name, price, quantitie in zip(name_list, price_list, quantitie_list) :
    print(f"{count}. {name}")
    count+=1
    print(f"가격: {price:,}원")
    print(f"수량: {quantitie}개")
    print(f"주문금액: {price*quantitie:,}원")

    total_price += price*quantitie
    if(max_price < price) :
        max_price = price
        max_name = name


print("===== 주문 결과 =====")
print(f"전체 주문 수량: {total_quantitie}개")
print(f"총 주문 금액: {total_price:,}원")
print(f"최고 주문 금액 상품: {max_name}")
print(f"최고 주문 금액: {max_price:,}원")
