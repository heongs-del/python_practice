import random, os, datetime

def comprehension():
    li = [n*1.5 for n in range(1, 7)]
    lotto = [random.randint(1, 45) for _ in range(6) ]

    print(li)
    lotto.sort()
    print(lotto)

def multi_three(count:int):
    '''
    1~100 사이의 모든 정수들 중 3의 배수에 해당하는 숫자들
    무작위로 count개 뽑아서 반환하기.
    '''
    li = [n for n in range(1, 101) if n%3 == 0]
    return random.choices(li, k=count)

    print(li)

def datetime_test():
    print(datetime.datetime.now())
    print(datetime.datetime.now().strftime('%y년 %m월 %d일, %H시 %M분 %S초'))
    one_year_ago = datetime.datetime(2025, 11, 12)
    delta = datetime.datetime.now() - one_year_ago
    print(f'{delta.days}일이 지남.')
    wife_birthday = datetime.datetime(2026, 12, 17)
    delta = wife_birthday - datetime.datetime.now()
    print(f'{delta.days}일 ({delta.seconds}초)남음.')

def random_test():
    print('랜덤정수:', random.randint(1, 45))
    lotto = []
    for _ in range(6):
        lotto.append(random.randint(1, 45))

    lotto = random.sample(range(1, 46), k= 6)
    print(lotto)

if __name__ == '__main__':
    random_test()
    comprehension()
    print(multi_three(4))
    print(random.randint)
    print(random.random())
    datetime_test()


    