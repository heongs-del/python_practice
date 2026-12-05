'''
숫자 야구게임
문제) 952(True)
 111, 122, 121(false) 숫자가 겹치면 안됨.
내가 말한 1번 숫자) 123
답) 1볼 
내가 말한 2번 숫자) 972
답) 2스트라익
내가 말한 3번 숫자) 147
답) 노볼
내가 말한 4번 숫자) 927
답) 1스트라익 1볼
내가 말한 5번 숫자) 952
답) 스트라익 아웃
'''
import random


def generate_secret():
  """중복 없는 3자리 랜덤 숫자를 생성합니다 (1~9 범위)"""
  numbers = list(range(1, 10))
  random.shuffle(numbers)
  return "".join(map(str, numbers[:3]))


def play_number_baseball():
  secret = generate_secret()
  print("⚾ 숫자 야구 게임을 시작합니다! (1~9 사이의 중복 없는 3자리 숫자)")
  # 테스트를 위해 정답을 확인하고 싶다면 아래 주석을 해제하세요.
  # print(f"(개발자용 정답: {secret})")

  attempt = 0

  while True:
    attempt += 1
    # 👇 [수정됨] 중괄호 위치를 {attempt}로 정확히 감싸고 바깥에 '번째 시도'를 적었습니다.
    guess = input(f"\n[{attempt}번째 시도] 3자리 숫자를 입력하세요: ")

    # 1. 입력 유효성 검사 (3자리 숫자인지, 중복 숫자가 없는지)
    if len(guess) != 3 or not guess.isdigit():
      print("⚠️ 오류: 1~9 사이의 3자리 숫자를 정확히 입력해주세요.")
      attempt -= 1  # 시도 횟수 차감 (잘못 입력한 것은 횟수에 치지 않음)
      continue

    if len(set(guess)) != 3:
      print("⚠️ 오류: 숫자가 겹치면 안 됩니다. (예: 111, 122 등 불가)")
      attempt -= 1  # 시도 횟수 차감
      continue

    # 2. 스트라익과 볼 판정 로직
    strikes = 0
    balls = 0

    for i in range(3):
      if guess[i] == secret[i]:
        strikes += 1  # 숫자와 위치가 모두 같으면 스트라익
      elif guess[i] in secret:
        balls += 1  # 숫자는 있으나 위치가 다르면 볼

    # 3. 결과 출력
    if strikes == 0 and balls == 0:
      print("답) 노볼")
    elif strikes == 3:
      print(f"답) 3스트라익! 축하합니다! {attempt}번 만에 맞히셨습니다! 🎉")
      break
    else:
      result_msg = []
      if strikes > 0:
        result_msg.append(f"{strikes}스트라익")
      if balls > 0:
        result_msg.append(f"{balls}볼")
      print(f"답) {' '.join(result_msg)}")


if __name__ == "__main__":
  play_number_baseball()