score = int(input("점수: "))

if score >= 90:
    print("A입니다")
elif score >= 80:
    print("B입니다")
elif score >= 70:
    print("C입니다")
else:
    print("F입니다")

age = int(input("나이: "))

if age >= 18 and age < 65:
    print("취업 가능 연령입니다")
elif age >= 65:
    print("은퇴 연령입니다")
else:
    print("미성년자입니다")
