def total(*args) :
    print(args) # 튜플로 묶음
    return sum(args)

rs = total(1,2,3,4,5,7,9,6) 
print(rs)


def introduce(name, *hobbies):
    print(name)
    for hobby in hobbies:
        print(hobby)

introduce("민수", "축구", "독서")