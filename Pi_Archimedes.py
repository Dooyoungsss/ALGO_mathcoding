diameter=2  # 원의 지름은 2
polygon=6   # 6각형으로 시작
side=1      # 6각형의 변의 길이는 1

n=10
for i in range(n):
    polygon = polygon * 2                # 다각형의 각을 2배로
    side = ( 2 - ( 4 - side**2 ) **.5 ) **.5  # 다각형 사이의 변 길이의 관계
    pi = side*polygon/diameter
    print(pi)
