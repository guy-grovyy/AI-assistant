import requests

api_key = '374079b37198426895d08a0a0131b40b'
api_address = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}'
json_data = requests.get(api_address).json()

def news():
    ar = []
    for i in range(3):
        ar.append(f"Number {i+1}: {json_data['articles'][i]['title']}")
    return ar

articles = news()


