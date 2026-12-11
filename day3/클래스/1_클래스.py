class Student :
    def __init__(self) : # 생성자
        pass

    def study(self) : 
    # 클래스 메소드 첫번째 인자는 무조건 self. self : 본인 객체를 나타내는 레퍼런스 주소
        print(f"{self.stuNo}는 공부 중!")

hong = Student() # 클래스의 생성자 호출
hong.stuNo = "1234"
hong.study()

kim = Student()

print(hong is kim) # False 