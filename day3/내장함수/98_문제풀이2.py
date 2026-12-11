emails = [
    "  USER01@gmail.com  ",
    "user02@naver.com",
    "USER01@GMAIL.COM",
    "hello123",
    "  user03@daum.net ",
    "user04@naver.com",
    "test@",
    "USER02@NAVER.COM",
    "admin@gmail.com"
]

cleaned = []
remove = []
domain_map = {}
for email in emails :
    clean_email = email.lower().strip()
    id = clean_email[:clean_email.find("@")] 
    domain = clean_email[clean_email.find("@")+1:]

    if domain.find("@") == -1 and id != "" and domain != "" and "." in domain:
        real_email = id+"@"+domain
        cleaned.append(real_email)
    else :
        remove.append(email)

duplicate_count = len(cleaned)
cleaned = list(set(cleaned))
duplicate_count -= len(cleaned)

print("===== 유효한 이메일 목록 =====")
for i, email in enumerate(sorted(cleaned), 1) :
    print(f"{i}. {email}")

print("===== 이메일 검사 결과 =====")
print(f"전체 이메일: {len(emails)}개")
print(f"잘못된 이메일: {len(remove)}개")
print(f"제거된 중복 이메일: {duplicate_count}개")
print(f"최종 유효한 이메일: {len(cleaned)}개")

print("===== 도메인별 회원 수 =====")
for email in cleaned :
    domain = email[email.find("@")+1:]
    domain_map[domain] = domain_map.get(domain,0)+1

for domain, cnt in sorted(domain_map.items()) :
    print(f"{domain} : {cnt}명")
# 이 코드, 쌤 꺼 참고하는 게 나아.