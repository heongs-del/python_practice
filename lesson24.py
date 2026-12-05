import requests, json, os

def input_locale(api_key:str):
    area = input('지역을 입력하세요(한글가능)>>>')
    return f'https://api.openweathermap.org/geo/1.0/direct?q={area},kr&appid={api_key}', area

def load_config(filename:str):
    with open(filename, 'r', encoding='utf-8') as f:
        cfg = json.load(f)
        return cfg['BASE_URL'], cfg['API_KEY']

def get_lat_lon(url:str):
    '''Geocoder URL을 입력받아서 위도와 경도를 추출하여 반환한다.'''
    res = requests.get(url)
    res.raise_for_status()
    result = res.json()[0]
    return str(result['lat']), str(result['lon'])

def make_url(base_url:str, lat:str, lon:str, api_key:str)-> str:
    return f'{base_url}?lat={lat}&lon={lon}&appid={api_key}'

if __name__ == '__main__':
    base_url, api_key = load_config('weather_config.json')
    geo_url, area = input_locale(api_key)
    print(geo_url)
    lat, lon = get_lat_lon(geo_url)
    print(f'{area}지역의 위도:{lat}, 경도:{lon}')
    url = make_url(base_url, lat, lon, api_key)
    print(url)
