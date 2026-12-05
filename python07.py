'''
반복문(while, for)
for 반복문

iternable(반복 가능한 객체): list, puple, set, dict, str, range, numpy ...
for 변수 in 반복가능한 객체:
'''

li = [10, 20, 30, 40, 50]
for num in li:
    print(num, end='\t')
print()

s = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
for num in s:
    print(num, end='\t')
print()


s = 'Hello Python'
for c in s:
    print(c, end='\t')
print()

dic = {'car':'자동차', 'grape':'포도', 'apple':'사과'}
for k in dic:
    print(f'{k} --> {dic[k]}', end='\t')
print()

for v in dic:
    print(v, end='\t')
print()

for k, v in dic.items():
    print(k, v,  end='\t')
print()

# 주어진 영문 문자열을 모두 대문자로 바꾸시오.
s = 'Nice to meet you'
for c in s:
    print(c.upper(), end='')
print()

# 자음만 출력
for c in s:
    if c not in 'aeiou':
        print(c, end='')
print()

li = ['삼성', '현대', 'LG', '애플', '테슬라']  # list
# 1: 삼성, 2: 현대
for idx, val in enumerate(li):
    print(f'{idx+1}:{val}')

print('='*50)

s = {'삼성', '현대', 'LG', '애플', '테슬라'}  # set
for idx, val in enumerate(s):
    print(f'{idx+1}: {val}')

print()

li1 = ['반', '이름', '국어', '영어', '수학']
li2 = [1, '홍길동', 100, 90, 80]
print(f'li1의 길이: {len(li1)}')
print(f'li2의 길이: {len(li2)}')
for col, val in zip(li1, li2):
    print(f'{col}:{val}')

print('='*50)

# range
for i in range(5):
    print(i, end='\t')
print()

for i in range(1, 5):
    print(i, end='\t')
print()

# for문을 이용하여 1부터 10까지의 합을 구하고 출력하라.
tot =0
for i in range(1, 11):  # range(s, n): s부터 시작해서 n-1까지 반복.
    tot += i
print(f'1부터 10까지의 합: {tot}')

# 2  4  6  8  10
for i in range(2, 11, 2):
    print(i, end='\t')
print()

# 10, 9, 8, 7, 6, 5, 4, 3, 2, 1 
for i in range(10, 0, -1):
    print(i, end='\t')
print()
