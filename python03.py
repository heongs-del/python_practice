'''
문자열(string)과 입력함수
'''


'''
num = 3.5 # float
num = '3.5' # string(str), 문자열

num1 = input('첫번째 정수를 입력하세요 >>>')
num2 = input('두번째 정수를 입력하세요 >>>')
print( num1 + num2 )
'''

'''

# 문자열의 기능
s = 'Hello World'

# 문자열의 인덱싱
print(s[0])  # H
print(s[2])  # l
print(s[-1]) # d
print(s[-5]) # W

# 문자열의 슬라이싱 : 문자열[시작인덱스:끝인덱스+1]
print(s[1:5]) 
print(s[:5]) # 시작 인덱스가 '0'이면 생략
print(s[6:]) # 마지막 인덱스는 생략

# 문자열의 길이 구하기
print(len(s))
'''

# 문자열의 보간 (String interpolation)
name = input('이름을 입력하세요 >>>')
age = input('나이를 입력하세요 >>>')

s = f'안녕하세요. 내이름은 {name}이고 나이는 {age}살입니다.'
print(s, type(s))

# 문제
# 상품명과 가격을 입력 받아서 아래 형식과 같이 출력하세요.
# xxx의 가격은 xxxx원 입니다.

prod = input('상품명을 입력하세요.>>>')
price = int(input('가격을 입력하세요.>>>'))
print(f'{prod}의 가격은 {price+1000}원 입니다.')

# 형변환(Typecasting)
# 형변환은 모든게 가능하지 않다. 주의하여 사용해야 한다.

price = int('1000') # 문자열(str)타입을 정수형(int)타입으로 변환해 준다.
# print = int('천') # error

pi = float('3.14')


# ok = bool('True')  # 1 true
ok = bool('False') # 0 false
# ok = bool(0) # 0 false
# ok = bool(0.0) # 0 false
# ok = bool(' ') # 0 false # 빈문자열(empty string) 0, 0.0과 함께 거짓으로 인정.
print(ok, type(ok))

s = str(1000) #정수형 에디터를 문자열형으로 변환
print(s, type(s))

print('프로그램 종료')

