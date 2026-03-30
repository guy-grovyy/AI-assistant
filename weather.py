import requests
import pyttsx3

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 180)


def speak(text):
    engine.say(text)
    engine.runAndWait()


def temp():
    api_key = 'a6380517e9901c757844691acf441883'
    api_address = f'http://api.openweathermap.org/data/2.5/weather?q=Chandigarh&appid={api_key}'
    json_data = requests.get(api_address).json()

    try:
        tem = round(json_data['main']["temp"] - 273.15, 1)  # Subtracting 273.15 to convert from Kelvin to Celsius
        return tem
    except KeyError:
        return None

def desc():
    api_key = 'a6380517e9901c757844691acf441883'
    api_address = f'http://api.openweathermap.org/data/2.5/weather?q=Chandigarh&appid={api_key}'
    json_data = requests.get(api_address).json()

    try:
        desc = json_data["weather"][0]["description"]
        return desc
    except KeyError:
        return None

