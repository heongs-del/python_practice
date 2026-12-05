import json
def read_json_file(filename:str):
    with open(filename, 'r', encoding='utf-8') as f:
        movies = json.load(f)
        for movie in movies:
            print(movie['제목'])
            print(movie['출연'])
            print()

def read_score_json(filename:str):
    with open(filename, 'r', encoding='utf-8') as f:
        scores = json.load(f)
        for score in scores:
            print(score.items())

def write_json_file(filename:str, data:list|dict):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f)

if __name__ == '__main__':
    read_json_file('scores.json')
    score = [
        {
            '이름':'홍길동',
            '국어': 100,
            '수학': 90,
            '영어': 80
        },
        {
            '이름':'아이유',
            '국어': 90,
            '수학': 90,
            '영어': 90
        },
        {
            '이름':'손흥민',
            '국어': 90,
            '수학': 70,
            '영어': 80
        }
    ]

    write_json_file('scores.json', score)
    read_json_file('scores.json')