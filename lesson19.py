# 잔액부족 에러를 정의함.
class NotEnoughBalancError(RuntimeError):
    super().__init__('잔액이 부족합니다')

# 출금액 이상 에러를 정의함.
class InvalidAmountError(RuntimeError):
    def __init__(self):
        super().__init__('출금액을 확인하세요')

class BankAccount:
    company = '한국은행' 
    def __init__(self, balance:int, number:str):
        self.balance = balance
        self.number = number

    def income(self, amount:int):
        self.balance += amount

    def withdraw(self, amount:int):
        '''
        출금기능:self.balance(잔액)가 amount(출금액)보다 크거나 같아야 한다.
        성공하면 잔고가 출금액을 변환한다.
        '''
        if self.balance < amount:
            # return None
            # Error를 유발시킴.
            # raise Exception객체
            raise NotEnoughBalancError()

        if amount == 0:
            raise InvalidAmountError()

        self.balance -= amount
        return self.balance, amount
        print('잔액이 부족하여 출금할 수 없습니다.')
        return None

    def show_info(self):
        print(f'{self.number}계좌의 잔고는 {self.balance:,}원 입니다')

    def __repr__(self):
        return f'계좌번호: {self.number}, 잔고:{self.balance}원'

    # 새로운 계좌에 +, -
    def __eq__(self, target):
        assert(isinstance(target, BankAccount))
        return self.number == target.number

    def __add__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount(self.balance + other.balance, '')
        return ret

    def __sub__(self, other):
            assert(isinstance(other, BankAccount))
            ret = BankAccount(self.balance - other.balance, '')
            return ret

if __name__ == '__main__':
    ba1 = BankAccount(1000, '12345')
    try:
        ba1.withdraw(1000)
        print(ba1)
    except (NotEnoughBalancError, InvalidAmountError) as e:
        print(e)
        
    