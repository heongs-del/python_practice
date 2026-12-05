'''
함수(function)
& : 엠퍼센드
| : 파이프라인
'''
# 함수의 정의
def subtract(n1:int|float, n2:int|float):
    return n1 - n2

def greet(to:str, msg:str='안녕하세요.'): # default값을 갖고 있는 msg는 앞으로 올수 없다.
    '''default parameter: 기본값이 정해져있고, 호출부에서 전달하지 않으면 기본값을 사용한다.
    default parameter는 반드시 우측부터 채워야 한다.'''
    print(f'{to}님, {msg}')

# 1부터 until까지의 합을 구하는 함수를 정의하세요.
# 이때 until값을 전달하지 않으면 기본값으로 100을 입력받도록 작성하세요.
def my_sum(until:int=100):
    total = 0
    for n in range(1, until+1):
        total += n
    return total

# 이름과 나라를 입력받아서 다음과 같이 출력하는 함수를 정의하세요.
# 손흥민 ---> 대한민국
# 메시 ---> 아르헨티나
# 이때 나라를 입력하지 않으면 기본적으로 대한민국을 출력하도록 함수를 정의하세요.
def print_player(name:str, country:str='대한민국'):
    print(name, country, sep='--->')

def name_to_sir_name(name:str):  #홍길동
    return name[0], name[1:]     #홍 길동  튜블분할


def total_avg(li:list):
    total = 0
    for n in li:
        total += n
    return total, total/len(li)
    '''리스트의 합과 평균을 구하여 각각 변환하는 함수'''

def print_values(*numbers:int|float|str):
    # 매개변수이름: 가변 길이 매개변수 ---> 이것의 본질은 튜플이다.
    for n in numbers:
        print(n, end='\t')
    # print(numbers)


def print_team(*players:str, team:str):
    print(f'팀이름: {team}')
    for name in players:
        print(name)

def min_max(*values:int|float):
    min = values[0]
    max = values[0]
    for n in values:
        if n > max:
            max = n
        if n < min:
            min = n
    return min, max

# 함수의 호출

print(subtract(1,10))
print(subtract(11.3, 10.91))
print(subtract(n2=5.456, n1=17.98))

greet('이형석','헬로우')
greet('이서연')

print(my_sum(15))
print(my_sum())

print_player('손흥민')
print_player('메시','아르헨티나')

ser, name = name_to_sir_name('이형석')
print(ser,name)

# ser, name = name_to_sir_name('홍길동')
print(total_avg([1,4,7,9,10]))
print_values(2,5,7,8,22,7)
print()
print_team('손흥민','이강인','황희찬', team='대한민국')

min, max = min_max(10, 40, 55, 2, 8, 12, 18)
print(f'min={min}, max={max}')
'''=========================================================='''
n = 1,2,3,4,5
print(type(n))

n1, n2, n3 = 2, 5, 8
print(type(n1), type(n2), type(n3))

mok, nam = divmod(18, 4)
print(mok, nam)
