''' 
반복문
    마크다운(Mark-Down,md)형식으로 내용을 입력할 수 있다.
'''
'''
While문
- while 조건식:
    조건식이 참인동안 실행될 반복문1
    조건식이 참인동안 실행될 반복문2
    조건식이 참인 동안 실행될 반복문n 
'''
'''
 조건식인 참인동안 계속 반복실행되며, 주어진 조건식이 거짓이 디면 즉시 반복문을 탈출한다.
 반복회수가 정해지지 않을 때 사용한다. 크롬화면이 x를 눌러야 끝나는 것과 같다.
'''
n = 0
while n < 5:
    print(f'n = {n}')
    n += 1


# a = ''
# while a != 'x':
#     a = input('종료하려면 x 를 입력하세요. >>>')
#     print(f'입력된 값:{a}') # x 를 입력하면 x를 출력 후 빠져나옴.
    # input문 이 없으니, 무한 반복에 빠짐.
    # while문은 true인 동안에는 반복, false가 되어야 빠져나옴.



# break문을 사용하여 while문 빠져나오기.
# a = ''
# while True:
#     a = input('종료하려면 x를 입력하세요.>>>')
#     if a == 'x':   # a의 값이 'x'이면
#         break      # while문을 즉시 탈출하라.
#     print(f'입력된 값:{a}')



# 1부터 10까지 합계 구하기
tot = 0
n = 1
while n <= 10:
    tot += n
    n += 1
print(f'1부터 10까지의 합:{tot}')



# 리스트에 있는 모든 값들을 출력해 보기.
li = [6, 7, 4, 9, 3, 1, 4, 0]
idx = 0
count = len(li)
while idx < count:
    print(li[idx], end='\t')
    idx += 1


print()



'''
# 1부터 99까지 옆방향으로 출력하기.
# 10의 단위로 줄바꿈하여 출력하기.
# 3의 배수에는 숫자를 출력하지 말고 '짝'이리고 출력하기.
# 3,6,9 게임을 완성하세요.!!!
# 3,6,9가 있는 숫자에 짝을 출력하고, 3이 2개는 짝짝
# 66은 짝짝(예
n = 1
while n < 100:
      # dan = n % 10  # 1의 자리를 구함.
      # ten = n//10   # 10의 자리수를 구함.
    ten, dan = divmod(n, 10)    # tp값인데, 몫과 나머지를 준다.
    clap = ''
    if ten % 3 == 0 and ten != 0:
        clap = '짝'
    if dan % 3 == 0 and dan != 0:
        clap += '짝' 
    print(n if clap=='' else clap, end ='\t')
    if n % 10 == 0:
        print()
    n += 1
'''

'''
n = 123456
print(n%10)  # 어떤 숫자든지 10으로 나누고 나머지만 취하면 1의 자리수를 구할 수 있다.
'''

'''
# 구구단
# 3단
n = 1
while n < 10:
    print(f'3 x {n} = {3*n}')
    n += 1
'''
'''
# 구구단
dan = 2
while dan < 10:
    n = 1
    while n< 10:
        print(f'{dan} x {n} = {dan*n}')
        n += 1
    dan += 1
    print()
'''
'''
n = 1
while n < 10:
    dan = 2
    while dan <10:
        print(f'{dan} x {n} = {dan*n:2d}', end='   ')
        dan += 1
    print()
    n += 1
'''

# 구구단 (2~5단 / 6~9단 나눠서 출력)
for start in (2, 6):
    n = 1
    while n < 10:
        dan = start
        while dan < start + 4:
            print(f'{dan} x {n} = {dan*n:2d}', end='   ')
            dan += 1
        print()
        n += 1
    print()