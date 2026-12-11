visitors = [
    ("민수", 25),
    ("지영", 12),
    ("수빈", 7),
    ("현우", 67),
    ("지민", 17)
]

free_cnt = 0
total_price = 0

def get_price(age) :
    if age < 8 :
        return 0
    elif age < 19 :
        return 10000
    elif age < 65 :
        return 20000
    else :
        return 5000

print("===== 놀이공원 입장료 안내 =====")
for visitor in visitors :
    
    if get_price(visitor[1])==0 :
        print(f"{visitor[0]} ({visitor[1]}세) : 무료")
        free_cnt += 1
    else :
        print(f"{visitor[0]} ({visitor[1]}세) : {get_price(visitor[1]):,}원")
        total_price += get_price(visitor[1])

print("===== 입장료 정산 =====")
print(f"전체 방문객: {len(visitors)}명")
print(f"무료 입장객: {free_cnt}명")
print(f"총 입장료: {total_price:,}원")
