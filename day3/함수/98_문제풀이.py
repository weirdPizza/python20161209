# 도서명과 대출 가능한 수량
books = {
    "파이썬": 3,
    "자바": 2,
    "데이터베이스": 1,
    "HTML": 0
}

# 회원 이름, 도서명, 대출 신청 수량
requests = [
    ("민수", "파이썬", 2),
    ("지영", "자바", 1),
    ("수빈", "파이썬", 2),
    ("현우", "HTML", 1),
    ("지민", "데이터베이스", 1),
    ("유진", "리액트", 1),
    ("서준", "자바", 1)
]

success_cnt = 0
total_book = 0
def check_available(books, book, request_cnt) :
    if book not in books :
        return "대출 실패 (존재하지 않는 도서)", False

    if books[book] == 0 :
        return "대출 실패 (남은 도서 없음)", False

    if books[book] < request_cnt :
        return "대출 실패 (수량 부족)", False

    return "대출 성공", True

def borrow_book(books, book, borrow_cnt=1) :
    books[book] -= borrow_cnt

print("===== 도서 대출 처리 결과 =====")
for name, book, request_cnt in requests :
    text, is_borrow = check_available(books, book, request_cnt) 
    if is_borrow :
        borrow_book(books, book, request_cnt)
        total_book += request_cnt
        success_cnt +=1
    print(f"{name} / {book} {request_cnt}권 : {text}")

print("===== 대출 결과 집계 =====")
print(f"전체 대출 신청: {len(requests)}건")
print(f"대출 성공: {success_cnt}건")
print(f"대출 실패: {len(requests)-success_cnt}건")
print(f"총 대출 도서: {total_book}권")

print("===== 남은 도서 현황 =====")
for book, cnt in books.items() :
    if cnt != 0 :
        print(f"{book} : {cnt}권")
    else :
        print(f"{book} : {cnt}권 (대출 불가)")
