import mymod연습 as mn
if __name__ == '__main__':
    lotto = []
    user = {}

mn.make_random_lotto(lotto)
mn.print_primary_lotto(lotto)
user = mn.make_user_lotto()
for k, v in user.items():
    count, rank = mn.match_lotto_numbers(lotto,v)
    mn.print_lotto(k, v, count, rank)

# print(f'{k}:{v}')
print('프로그램 종료')

