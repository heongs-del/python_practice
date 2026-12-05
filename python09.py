'''
함수(function): 재사용 가능한 코드를 정의하고, 호출할 수 있도록 한 코드 블록.
정의(define): 
    def 함수명(매개변수들...):
호출(call): 호출하기 전에 반드시 먼저 정의가 되어 있어야 한다.

매개 변수: 함수 입장에서 보면, 입력값을 담는 변수, parameter, argument, 
    반드시 호출부에 의해서 초기화 되어야 한다.
return: 함수를 즉시 종료시키면서 호출부에 결과를 반환한다.
'''

# n1 = 10
# n2 = 5
# print(n1 + n2)

# 함수의 정의
def greet(message):
    return f'{message}, 반갑습니다.'

def add(n1, n2, n3):
    return n1 + n2 + n3

def my_sum(until):
    '''1부터 n까지의 합을 구하여 결과를 반환하는 함수'''
    total = 0
    for n in range(1, until+1):
        total += n
    return total

# def my_append(li):
#     li.append(n)

li = [1,2,3,4,5]
def my_append(li, n):
    li.append(n)
    print(li)

def my_logger(error, msg):
    print(f'에러발생:{msg}, code ({error})')

# 함수의 호출
print(greet('안녕'))
print(greet('좋은 아침'))

print(add(1, 2, 3))

print(my_sum(10))

my_logger(100, '파일이 없습니다.')
my_append(li,3)
