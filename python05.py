'''
컬렉션(collection)
데이터를 묶음의 형식으로 체계적인 방식으로 관리하는 자료구조.

1. 리스트(list)
2. 튜플(tuple)
3. 세트(set)
4. 딕셔너리(dictionary)
'''

# list
'''
- data의 추가 수정 삭제가 가능하다.
- 순서가 보장되어 있는 구조이다. --> 인덱싱과 슬라이싱이 가능하다.
- data의 중복 저장이 가능하다.
- 리스트는 대괄호[]로 표시한다.
'''
li = [10,20,30,40,50]
print(li, type(li))

# 추가
li.append(60) # 리스트의 가장 마지막에 데이터를 추가한다.
print(li)

# 삭제 : 값을 주어 삭제 --- remove
li.remove(60)
print(li)
# 삭제 : 순번을 주어 삭제 --- pop
li.pop(0)
print(li)

# 인덱스(index): 순번, 항상 0부터 시작
print(li[0])
print(li[1])
print(li[-1])

# 수정
li[0]=15
print(li)

# 삽입 (중간에 끼워넣기)
li.insert(1,20)  # 1번 인덱스 위치에 20을 삽입.
print(li)
li.append(20)
print(li)
print(li[1:5])  # 1~5-1 까지, 슬라이싱은 리스트가 바뀌는 것이 아니다. 단지 그렇게 보이게 하는 것일 뿐.
print(li[:4]) # 0~4-1까지 자름.
print(li[4:]) # 4~ 끝까지 자람.

li = ['Hello', 3.14, 100, True]
print(li)

li = [50, 20, 30, 10, 40]
li.sort()  # 오름차순 정렬 --> 리스트 값들의 순서를 오름차순으로 재정렬.
print(li)
li.sort(reverse=True) # 내림차순 정렬
print(li)
print(len(li)) # list에는 5개의 item이 있다.

num = '100000' #len은 숫자는 안된다.
print(len(num))

# 빈 리스트 만들기
li = [] # list와 같은 내용이고 약속.
li = list() # 리스트 기본형
print(len(li))

# 튜플
'''
- 리스트와 같이 데이터의 순서를 보장한다. -> 인덱싱과 슬라이싱이 가능하다.
- 튜플은 파이썬에서 소괄호()로 표현한다.
- 데이터의 추가, 수정, 삭제가 불가능하다.
- 원본 그대로임을 보장하기 위해 사용한다.
- 데이터에 분할 합병 기능을 지원한다.
'''

tp = (1,2,3,4,5)
print(tp, type(tp))
print(tp[0]) # 1
print(tp[-1]) # 5
print(tp[:4]) # 0~4-1 (1,2,3,4)
print(tp[4:])
print(len(tp))

tp.count(1) #tp안에 1이 몇개 있는가?
print(tp.count(1))
tp.index(1) # tp안에 1이라는 데이터가 몇번째 인덱스에 위치하는가?
print(tp.index(1))

# 튜플의 병합
tp = 'a', 'b', 'c', 'd'
print(tp)

li = [10,20,30,40,50]
tp = tuple(li)
print(id(li)) # list와 tuple은 숫자가 같아도 id가 다르다.
print(id(tp))
li.append(10)
print(li)  # 10 추가 변화. 
print(tp)  # 10이 추가되지 않음. 변함 없음.

# 세트(set)
'''
- 데이터의 추가, 수정, 삭제가 가능하다.
- 중괄화{}로 표현한다.
- 순서를 보장하지 않는다. -> 인덱싱, 슬라이싱 불가함.
- 중복 데이터를 허용하지 않는다.(리스트는 되고, 세트는 안됨)
- 본질이 집합이다.!!
'''

s = {10,20,30,40,50,60,70,80,90,100}
print(s,type(s))
# print(s[0]) -> error, 인덱싱 안됨.

# 데이터 추가
s.add(15)
print(s) # 순서가 없다.

# 삭제: 데이터를 지정하여 삭제한다.
s.remove(20)

# 수정 : 수정할 data를 삭제하고, 새로운 data를 입력한다.
s.remove(80)
s.add(110) # 80 -> 110 으로 수정
print(s)
s.add(110)
s.add(110)
s.add(110) # 이미 있는 숫자를 추가로 해도 집합의 개념이므로 1개만 카운트된다.
print(s)

li = [1,1,1,2,2,2,2,2,3,3,5,6]
print(li)
# list를 이용하여 set를 생성한다.
s = set(li)
print(s)
print(li)

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
s3 = s1.union(s2) # s1을 주체로하여 s2를 합집합 처리하여 결과를 s3에 대입.
print(s3, type(s3))
s3 = s1.intersection(s2) # s1을 주체로하여 s2를 교집합 처리하여 결과를 s3에 대입.
print(s3, type(s3))
s3 = s1.difference(s2) # s1에서 s2와 다른 데이터만 s3에 대입.
print(s3)
s3 = s2.difference(s1) # s2에서 s1과 다른 데이터만 s3에 대입.
print(s3)
print(s1)
print(s2)

'''
s1.intersection_update(s2)
print(s1) # intersection(교집합)된 data를 s1으로 update함. 
print(s2) # s2는 그대로 임.
'''
s1.difference_update(s2)
print(s1) # s2와 다른 값을 s1에 update함. {10,20,30}

# 딕셔너리(dict)
'''
데이터를 키(key)와 값(value)의 쌍(couple)의 형식으로 관리하는 자료 구조.
파이썬에서 중괄호{}의 주인공은 딕셔너리다.
:(콜론)으로 키(key)와 값(value)를 구분한다. {key:value}
key는 절대 중복될 수 없다. 값은 얼마든지 중복 가능하다.
데이터의 추가, 수정, 삭제가 가능하다.
'''

di = {'one':1, 'two':2, 'three':3}
di = {1:'하나', 2:'둘', 3:'셋', 1:'one', 'three':3} # key는 중복될 수 없다.
print(di, type(di), len(di))  # {1: 'one', 2: '둘', 3: '셋', 'three': 3} <class 'dict'> 4

# 추가 : 딕셔너리에 없는 키를 주어 값을 대입하면 추가이다.
di[4] = '넷'
print(di)

# 수정 : 이미 존재하는 키를 주어 값을 대입하면 수정이다.
di[1] = '하나'  # 1:'one' 으로 표현되던 것이 1:'하나'로 변경 됨.
print(di) 

# 삭제:
di.pop(1)
di.pop('three') 
print(di)  # {2: '둘', 3: '셋', 4: '넷'}

di ={'한글':'Korean', '자동차':'Car', '하나':'One','도시':'City'}
print(len(di))
print(di['한글'])  # 177 line 참조, di[1] = '하나' 대괄호 이유.
print(di.keys())
print(di.values())
print(di.items())

keys = list(di.keys()) # list형으로 변환
print(keys)
print(keys[2])

values = list(di.values())
print(values)
print(values[3])

items = list(di.items())
print(items, type(items))
print(items[0], type(items[0]))

k, v = items[0]
print(k, v)

# 엑셀에서 head부에 항목, 금액 ->  Key: 항목, 금액
# 항목 열에 수입, 관리비, 간식 -> list :['수입','관리비','간식']

di = {
    '항목': ['수입','관리비','간식'],
    '금액': [10000, 100, 200]
}
print(di, type(di))

li = [
    {'수입':10000},
    {'관리비': 100},
    {'간식': 200}
]
print(li, type(li))
print(li[0], type(li[0]))

# API --> JSON(JavaScript Object Notation): 리스트 + 딕셔너리

# immutable: int, float, bool, str, tuple (변경할 수 없는 것): 키로 올 수 있는 것.
# mutable : list, set, dict (변경 되는 것) : 키로 올수 없다. value로만 올 수 있다.

'''
구글에서 news API
TMDb API 
 API값을 이용하여 나만의 홈페이지 작성??
'''
# \\192.168.0.254  # 학원 저장장소