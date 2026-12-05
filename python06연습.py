# n = 0
# while n < 10:
#     print(f'n = {n}')
#     n += 1

# a = ''
# while a != 'x':
#     a = input('종료하려면 x 를 입력하세요.>>>')
#     print(f'입력된 값:{a}')

# a = '' 
# while True:
#     a = input('종료하려면 x를 입력하시요.>>>')
#     if a == 'x':
#         break
#     print(f'{a}')


# tot = 0
# n = 1
# while n <= 10:
#     tot += n
#     n += 1
# print(f'1부터 10까지의 합: {tot}')

# li = [3, 6, 1, 8, 6, 10]
# ind = 0
# count = len(li)
# while ind < count:
#     print(li[ind], end ='\t')
#     ind += 1

# n = 1
# while n < 100:
#     print(f'{n:2d}', end='   ')
#     if n % 10 == 0:
#         print()
#     n += 1


# n = 1
# while n < 100:
    
#     print(f'{n:2d}', end='   ')
#     if n % 10 == 0:
#         print()
#     n += 1


n = 1
while n < 100:
    ten, dan = divmod(n, 10)
    clap = ''
    if ten % 3 == 0 and ten != 0:
        clap = '짝'
    if dan % 3 == 0 and dan != 0:
        clap += '짝'
    print(n if clap == '' else clap, end= '\t')
    if n % 10 == 0:
        print()
    n += 1

# dan = 2
# while dan < 10:
#     n = 1
#     while n < 10:
#         print(f'{dan} X {n} = {dan*n}')
#         n += 1
#     dan += 1
#     print()

# n = 1
# while n < 10:
#     dan = 2
#     while dan < 10:
#         print(f'{dan} x {n} = {dan*n:2d}', end='   ')
#         dan += 1
#     print()
#     n += 1

# dan = 2
# while dan < 10:
#     n = 1
#     while n < 10:
#         print(f'{dan} x {n} = {dan*n:2d}', end='  ')
#         n +=1
#     print()
#     dan += 1

def calculation_average(scores):
    sum = 1
    for score in scores:
        sum += score
    average = sum / len(scores)
    return average

average1 = calculation_average([55, 75, 90])
average2 = calculation_average([95, 90, 100])

print(average1)
print(average2)

    

