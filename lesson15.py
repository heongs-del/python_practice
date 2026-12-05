'''
숫자 야구 게임
몇번만에 맞추는지?
'''
import random

class BaseballNumber:
    def __init__(self):
        self.number = random.sample(range(1, 10),k=3)

    def __repr__(self):
        li = [ str(s) for s in self.number ]
        return ' '.join(li)

    def validation(self, q:int):
        if not isinstance(q, int):
            return False

        s = str(q)
        if len(s) !=3:
            return False

        return(s[0] != s[1]) and (s[0] != s[2]) and (s[1] != s[2])

    def query(self, q:int):
        assert(self.validation(q))
        li = [int(n) for n in str(q)]

        strike, ball = 0, 0
        for i, n in enumerate(li):
            if n in self.number:
                idx = self.number.index(n)
                if i == idx:
                    strike += 1
                else:
                    ball += 1

        return f'{strike}스트라이크, {ball}볼', strike == 3

if __name__ == '__main__':
    com_num = BaseballNumber()
    while True:
        user = int(input('3자리 숫자를 입력하세요.>>>'))
        output, result = com_num.query(user)
        print(com_num, output, result)
        if result:
            break



