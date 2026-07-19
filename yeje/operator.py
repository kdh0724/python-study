a = 17
b = 5

# 산술 연산자
print(a + b)  # 더하기
print(a - b)  # 빼기
print(a * b)  # 곱하기
print(a / b)  # 나누기
print(a // b)  # 몫만
print(a % b)  # 나머지
print(a**b)  # 거듭제곱

# 비교 연산자
print(a == b)  # 같은가?
print(a != b)  # 다른가?
print(a > b)  # a가 b보다 큰가?
print(a < b)  # a가 b보다 작은가?
print(a >= b)  # a가 b 이상인가?
print(a <= b)  # a가 b 이하인가?

# 논리 연산자
## and: 둘 다 참이어야 참
print(True and True)  # True
print(True and False)  # False
print(False and False)  # False

## or: 하나라도 참이면 참
print(True or False)  # True
print(False or False)  # False

## not: 반대로 바꿈
print(not True)  # False
print(not False)  # True

x = 10
y = 20
z = 30

print(x < y and y < z)
print(x > y or z > x)
print(not (x == y))
print((x < y) and (y < z) and (z > 10))
