total = 0  # 합을 담을 상자 (반복문 전에 만들기)

for i in range(1, 11):
    total = total + i  # 매 반복마다 i를 더하기

print(total)  # 반복 끝난 후에 출력

for i in range(1, 11):
    if i % 2 == 0:
        print(i)
