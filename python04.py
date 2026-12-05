'''
연산자(Operators)

1. 산술연산자: +, -, *, /, //, %, **
2. 대입연산자: =, +=, -=, *=, /=, //=, %=, **=
3. 관계(비교)연산자: >, >=, <, <=, ==, !=
4. 논리연산자: and, or, not
5. 포함연산자: in, not in
6. Identity연산자: is, is not
7. 부호연산자: +, -
8. 선택(삼항)연산자: 값1 if 조건식 else 값2
9. 기타연산자: +, *
10. 비트연산자: &, |, ~, ^, <<, >>

'''

# 1. 산술연산자: +, -, *, /, //, %, **
n1 = 10
n2 = 3
print(n1/n2)
print(n1//n2)
print(n1%n2)
# print(n1/0) # 컴퓨터에서는 0 으로 나누면 에러가 발생한다.
print(n1**n2) # 거듭제곱 연산자

# 2. 대입연산자: R.Value를 L.Value에 대입하라는 명령어.
n3 = n1
# L.Value: 무조건 변수만 올 수 있다.
# R.Value: 변수, 상수, 연산, 함수, 기타 등등 ...
# +=, -=, *=, /=, //=, %=, **=
# n3=0
n3 = n3 + n1 # 누적연산
# n3 = n3 + n1 # 누적연산
# n3 += n1
# print(n3)
# n3 -= n1
# print(n3)
n3 *= n1
print(n3)
# 3. 관계(비교)연산자: >, >=, <, <=, ==, !=
n1 = 10
n2 = 3
n3 = n1 > n2
print(n3)

n3 = n1 == n2  # n1과 n2가 같은지 컴퓨터에게 물어보는것.
print(n3)  

n3 = n1 != n2  # n1과 n2가 다른지 컴퓨터에게 물어보는것.
print(n3)

# 4. 논리연산자: and, or, not
# 논리연산자는 논리값들 끼리만 연산을 허용한다.
n3 = n1  == n2 and n1 <= n2
print(n3)

n3 = n1 != n2 or n1 <= n2
print(n3)

# 7. 부호연산자: +, -
n3 = -n1  # 부호를 바꾼다., n1을 바꾸지 않는다.

# 8. 선택(삼항)연산자: 값1 if 조건식 else 값2
n1 = int(input('정수를 입력하세요. >>>'))
n3 = '짝수' if n1%2 == 0 else '홀수'
print(n3)

# 기타연산자: +, *
# +: 이어 붙이기
# *: 반복 시키기, '*'뒤에는 정수가 와야한다.
s1 = '하이'
s2 = '바이'
print(s1+s2)
print(s2*3)  # s2를 3번 반복시켜라.

# 6. 아이덴티티연산자: is, is not
n1 = 10
print(id(n1))
n2 = int(input('정수를 입력하세요. >>>'))
print(id(n2))

print(n1==n2)
print(n1 is n2)

li1 = [1,2,3]  # 리스트 
li2 = []
li2.append(1) 
li2.append(2)
li2.append(3)
print(li1)
print(li2)
print(li1 is li2) # identity확인결과 주소가 다름.
print(id(li1))
print(id(li2))




