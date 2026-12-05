import random

def sum(*args):
    tot = 0
    for n in args:
        tot += n
    return tot

def avg(*args: int|float):
    return sum(*args)/len(args)

def print_values(*args:int|float):
    print(*args)

def make_random_lotto(li:list[int], start:int=1, end:int=45, count:int=6):
    tmp = random.sample(range(start, end+1), k=count)
    li.clear()
    for n in tmp:
        li.append(n)
    s = set(li)
    assert len(s)==count
    li.sort()

def make_user_lotto(start:int=1, end:int=45, count:int=6, line:int=5):
    di={}
    for n in range(line):
        li = []
        make_random_lotto(li, start, end, count)
        key = f'라인{n+1:02d}'
        di[key] = li
    return di

def rank_count(count: int) -> str:
    match count:
        case 6:
            return '1'
        case 5:
            return '2'
        case 4:
            return '3'
        case 3:
            return '4'
        case _:
            return '꽝'

def match_lotto_numbers(lotto:list[int], user:list[int]) -> tuple[int, str]:
    count = 0
    for n in user:
        if n in lotto:
            count += 1

    return count, rank_count(count)

def print_lotto(line:str, li:list[int], count:int=0, rank: str='꽝'):
    print(line, end=': ')
    for n in li:
        print(f'{n:02d}', end=' ')

    print('|', end=' ')
    print(f'{count}개', end=' ')
    print(f'{rank}', end='\n' if rank == '꽝' else '등\n')

def print_primary_lotto(li: list[int]):
    print("당첨번호:", end=" ")
    for n in li:
        print(f"{n:02d}", end=" ")

    print()
    print("=" * 40)



