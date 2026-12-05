'''
객체지향형 프로그래밍(Object oriented Programming, OOP)0
'''
num = 10
pi =3.14
name = '홍길동'
li = [1,2,3,4,5]
di = {}
print(num, type(num))
print(name, type(name))
print(li, type(li))

class Person:
    def __init__(self, name:str, age:int, gender:str):
        '''
        class의 생성자(Constructor)
        '''
        self.name = name
        self.age = age
        self.gender = gender

    def introduce(self):
        '''자기 자신을 소개하는 기능'''
        print(f'안녕하세요. 저의 이름은 {self.name}이고, 나이는 {self.age}살 입니다.')

    def __repr__(self):
        return f'{self.name}'
    def __str__(self):
        return f'{self.name}({self.age})'

    def __eq__(self, target):
        assert(isinstance(target, Person))
        return self.name == target.name and self.age == target.age and self.gender == target.gender


'''
크래스 이름은 BankAccount 이다.
데이터요소로 balance(잔액, int), number(계좌번호, str)를 갖습니다.
기능은 다음과 같습니다.
1. 잔액과 계좌번호를 입력으로 받는 생성자를 정의하시오. 내부의 데이터요소 잔액과 계좌번호 초기화.
2. 입금 기능(income) 정의 : amount(금액)를 받아서 balance를 증가 시킵니다.
3. 출금 기능(withdraw) 정의 : amount(금액)를 받아서 balance를 감소 시킵니다.
4. 잔고 보기(show_info) 정의 : 'xxxxxxxxx계좌의 잔고는 xxxxx원 입니다.'를 출력.

계좌번호 123456번의 잔액 1000원으로 ba1 만들기.
계좌번호 abcdef번의 잔액 2000원으로 ba2 만들기.
각 계좌의 입금, 출금 기능 호출하기.
각 계좌의 show_info()기능 호출하기.
'''
# BankAccount 클래스 정의
class BankAccount:
    company = '한국은행'

    def __init__(self, balance:int, number:str):
        self.balance = balance
        self.number = number

    def income(self, amount:int):
        self.balance += amount

    def withdraw(self, amount:int):
        self.balance -= amount

    def show_info(self):
        print(f'{self.number}계좌의 잔고는 {self.balance:,}원입니다.')

    # BankAccount 객체를 출력하면 계좌번호 : xxxxxxx, 잔고: xxxx원과 같이 나오도록 지원하세요.
    # BankAccount 객체를 서로 비교했을때, 계좌번호와 잔고가 같다면,
    # 서로 같은 계좌임을 인정하는 코드를 추가하세요.

    def __repr__(self):
        return f'계좌번호: {self.number}, 잔고: {self.balance}원'

    # 새로운 계좌에 +. -
    def __eq__(self, target):

        assert(isinstance(target, BankAccount))
        return self.number == target.number and self.balance == target.balance

    def __add__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount(self.balance + other.balance, '')
        return ret

    def __sub__(self, other):
        assert(isinstance(other, BankAccount))
        ret = BankAccount(self.balance - other.balance, '')
        return ret


# Person class 호출
if __name__ == '__main__':
    num1 = int(10)
    num2 = int(20)
    hong = Person('홍길동', 10, '남자')  # 객체를 생성한다.
    son = Person('손흥민', 30, '남자')
    iu = Person('아이유', 20, '여자')
    hong.introduce()
    son.introduce()
    iu.introduce()

# BankAccount class 호출
    ba1 = BankAccount(1000, '123456')
    ba2 = BankAccount(2000, 'abcdef')
    print(f'ba1의 컴퍼니는 {ba1.company}이고, ba2의 컴퍼느는 {ba2.company}다')
    print(f'BankAccount클래스의 컴퍼니는 {BankAccount.company}이다')

    print()
    print('BankAccount 클래스의 값을 국민은행으로 바꿈')
    BankAccount.company = '국민은행'
    print(f'b1의 컴퍼니는 {ba1.company}이고, b2의 컴퍼느는 {ba2.company}다')
    print(f'BankAccount클래스의 컴퍼니는 {BankAccount.company}이다.')

    ba1.income(5000)
    ba2.income(2000)

    ba1.withdraw(2000)
    ba2.withdraw(3000)

    ba1.show_info()
    ba2.show_info()

    print(ba1)
    print(ba2)
    if ba1 == ba2:
        print(f'{ba1}과 {ba2}는 같습니다.')
    else:
        print(f'{ba1}과 {ba2}는 다릅니다.')

    ba3 = ba1 + ba2
    print(ba3, type(ba3))
    ba3 = ba1 - ba2
    print(ba3, type(ba3))
    


    hong.name = '홍길동'
    son.name = '손흥민'
    iu.name = '아이유'
    