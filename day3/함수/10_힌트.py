list = [1,2,3]
print(len(list))

def add(x:int, y:int) -> int :
    """두 정수를 더한 결과를 반환합니다.""" # 얜 함수를 설명하는 설명문
    return x+y
# 함수에 마우스 올리면 나오는 설명(힌트) 설정
# 함수() 뒤에 '->' 로 리턴 힌트 설정 가능.

print(add(3,5))