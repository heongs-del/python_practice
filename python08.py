# for문
# for _ in range(5):
#     for _ in range(5):
#         print('*', end='')
#     print()

# for dan in range(2, 10):
#     for gop in range(1, 10):
#         print(f'{dan} x {gop} = {dan*gop}')
#     print()

# for gop in range(1, 10):
#     for dan in range(2, 10):
#         print(f'{dan} x {gop} = {dan*gop:2d}', end='  ')
#     print()
print('='*50)

s = 'Nice To Meet you'
for c in s:
    if c in 'aeiou':        
        continue
    print(c, end='')
print()

print('='*50)

# 문제 다음 주어진 리스트에서  모든 원소들의 합과 평균을 구하고 출력하라.
li = [10, 9, 5, 3, 10, 4, 6]
tot = 0
for n in li:
    tot += n
print(f'{'합계':>5}:{tot}') # :>5오른쪽으로 5자리 확보하여 정렬
print(f'{'평균':>8}:{tot/len(li):.4f}')  # f는 float
