def show_info(**kwargs) :
    print(kwargs, type(kwargs)) # 딕셔너리
    for k, v in kwargs.items() :
        print(f"{k} : {v}")

show_info(name="유나", age=30, addr="인천")