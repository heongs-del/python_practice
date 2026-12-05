# 5f1eaea7865e4c96a111a082d587df7f

import requests
di = {
        'status':'OK',
        'totalresults': 100,
        'articles': [
        {
            'author':'홍길동',
            'title':'AI로 인해 대한민국 시험은 끝났습니다',
            'description':'어쩌고 저쩌고..',
            'publishedAt':'2026-11-24 20:00:00'
        },
        {
            'author':'손흥민',
            'title':'축구 국가대표 1:0 승리',
            'description':'어찌하리 룰루랄라',
            'publishedAt':'2026-11-23 19:00:00'
        }
    ]
}

print(di['articles'][1]['title'])
# API(Application Programming)
# JSON(JavaScript Object Notation)

di_movies = {
        'status':'OK',
        'movie_count': 3,
        'movies': [
        {
            '제목':'가능한 사랑',
            '감독':'이창동',
            '출연':'조인성, 설경구',
            '날짜':'2026년'
        },
        {
            '제목':'미션임파서블',
            '감독':'모름',
            '출연':'톰크루즈',
            '날짜':'2024년'   
        },
        {
            '제목':'밀양',
            '감독':'모름',
            '출연':'전도연, 송강호',
            '날짜':'2012년'   
        }
    ]
}

# di_movie에서 톰크루즈를 출력하세요.
# di_movie에 들어있는 데이터 개수가 3개인지 확인하는 코드를 짜세요.
print(di_movies['movies'][1]['출연'])
assert(len(di_movies['movies'])==3)

res = requests.get('https://newsapi.org/v2/everything?q=tesla&from=2026-10-29&sortBy=publishedAt&apiKey=5f1eaea7865e4c96a111a082d587df7f')
# print(res.json())
news = res.json()
print(type(news))
print(news['status'])
print(news['totalResults'])
# print(articles[0], type(articles[0]))

