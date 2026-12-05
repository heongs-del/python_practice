'''
출력문(출력함수) : print()
'''

print(100)

age = 50
print(age)

name = '홍길동'
address = '''
화성시
동탄반석로 41
619-601'''
price = 10000
dist = 45.195

print('나이', 100, age)
print('안녕하세요, 내이름은', name, '입니다')
print('주소는', address,'이고', '거리는', dist,'km입니다.')

print(1,2,3,4,5,6,7,8,9,10)
print(1,2,3,4,5,6,7,8,9,10, sep='-')
print(1,2,3,4,5,6,7,8,9,10, sep=' and ')
print(1,2,3,4,5, sep='-', end='-')
print(6,7,8,9,10, sep='-')
print(1,2,3,4,5,6,7,8,9,10, sep=' and ', end='\n ')
print(11,12, sep='---')

# 제어문자: 커서를 제어하는 특별한 기능을 갖는 문자.
# \n: end문칸 - 커서를 다음줄 첫째칸으로 이동시킴. 

