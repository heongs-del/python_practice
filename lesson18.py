'''
예외 처리

에러의 종류:
1. 문법 에러: 들여쓰기 잘못, 매개변수 순서를 다르게 줌. ...emd
2. 런타임 에러(runtime error):실행중 발생하는 에러. 
3. 논리 에러(logical error): 격과가 의도한 대로 나오지 않음.

'''
# requests : 인터넷의 서버로부터 데이터를 요청하고, 요청한 데이터를 방아오는 기능을 수행한다.
import requests

# def add(n1: int=0, n2: int=0)
#   return n1 + n2

# try:
#     n = 10
#     va1 = input('정수를 입력하세요>>>')
#     va1 = int(va1)
#     va1 = int(input('정수를 입력하세요.>>>'))
#     print(f'n은 10이고 입력된 값은 {va1}입니다.')
#     print(n + va1)

# except TypeError as e:
#     print('값을 정수로 입력해야 합니다.')

# except ValueError as e:
#     print(f'올바른 입력인지 확인하세요: 입력값={va1}')


li = [1,2,3,4,5,6,'7',8,9,10]
tot = 0
for n in li:
    try:
        tot += n
    except TypeError as e:
        print('잘못된 데이터가 있음', n, type(n))
        # except문에서는 내부가 복잡하지 않아야 한다.
        # if type(n) != type(int):
        #   tot += int(n)

print('합계',tot)
print('평균', tot/len(li))

try:
    res = requests.get('https://www.naver.com')
    res.raise_for_status()
    print(res.text)

except requests.HTTPError as e:
    print('HTTPError:', e)
except requests.ConnectionError as e:
    print('데이터를 받을 수 없습니다', e)

except Exception as e:
    # 위에서 대응하지 않은 에러가 발생할 경우 여기에서 처리됨.
    print('알 수 없는 에러가 발생함.', e)
    




print('프로그램 정상 종료됨.')