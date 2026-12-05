"""
이것은 테스트 모듈입니다.
다음과 같은 함수가 있어요.
sum()
avg()
print_values()
doc-string은 마크다운(mark-down)형식으로 만들어 놓는다.

HTML(Hyper Text Mark-up Language) --> 단순한 것이 Mark-down 이다.
"""

import random

# python 12.py
def sum(*args):
  tot = 0
  for n in args:
    tot += n
  return tot


def avg(*args: int | float):
  return sum(*args) / len(args)


def print_values(*args: int | float):
  """
  테스트
  """
  print(*args)

# python14.py

def make_random_lotto(li: list[int], start: int = 1, end: int = 45, count: int = 6):  # mutable
  tmp = random.sample(range(start, end + 1), k=count)  # 임시 결과 만들기.
  li.clear()  # 리스트 비우기
  for n in tmp:
    li.append(n)  # 만들어진 임시결과를 li에저장하기
  s = set(li)  # set로 변환. 중복값을 갖지 않는 특성.
  assert len(s) == count  # debug (디버그)
  li.sort()  # 정렬.


def make_user_lotto(start: int = 1, end: int = 45, count: int = 6, line: int = 5):
  di = {}
  for n in range(line):
    li = []
    make_random_lotto(li, start, end, count)
    key = f"라인{n+1:02d}"  # 라인01, 라인02, 라인03 ...
    di[key] = li  # 딕셔너리에 데이터를 추가함.
  return di


def rank_count(count: int) -> str:
  match count:
    case 6:
      return "1"
    case 5:
      return "2"
    case 4:
      return "3"
    case 3:
      return "4"
    case _:
      return "꽝"


def match_lotto_numbers(lotto: list[int], user: list[int]) -> tuple[int, str]:
  count = 0
  for n in user:
    if n in lotto:  # 사용자 구매 번호가 lotto에 있으면
      count += 1  # 카운트를 1 증가 시킴.

  return count, rank_count(count)


def print_lotto(line: str, li: list[int], count: int = 0, rank: str = "꽝"):
  print(line, end=": ")
  for n in li:
    print(f"{n:02d}", end=" ")

  print(" | ", end=" ")
  print(f"{count}개", end=" ")
  print(f"{rank}", end="\n" if rank == "꽝" else "등\n")


def print_primary_lotto(li: list[int]):
  """
  당첨번호를 받아서 아래와 같이 출력

  당첨번호 : 01 02 03 04 05 06
  ========================================
  """
  print("당첨번호:", end=" ")
  for n in li:
    print(f"{n:02d}", end=" ")

  print()
  print("=" * 40)


pass  # pass를 안쓰면 error표시 또는 ...

print(f"mymod의 __name__의 값: {__name__}")  # 무조건 실행됨. (lesson12에서)
if __name__ == "__main__":  # 밑에 코드는 테스트 코드다.
  sum()
  avg()

#   print_values(1, 2, 3, 4, 5)
#   print(f"합계:{__m__}, 평균: {__a__}")