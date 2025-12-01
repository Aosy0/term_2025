import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 35.6895, 
    "longitude": 139.6917,
    "current": "temperature_2m,weather_code", # 欲しいデータ：気温と天気コード
    "timezone": "Asia/Tokyo"
}

response = requests.get(url, params=params)
data = response.json() # 取得したデータを辞書型(JSON)に変換

# print("データの型:", type(data))
# print("データの中身:", data)

current = data["current"] 

# print(f"現在の気温: {current['temperature_2m']} ℃")
# print(f"天気コード: {current['weather_code']}")

weather_code = data["current"]["weather_code"]
if weather_code == 0:
    print("天気: 快晴")
elif weather_code <= 3:
    print("天気: 曇り")
elif 50 <= weather_code <= 69:
    print("天気: 雨")
elif weather_code >= 95:
    print("天気: 雷雨")
else:
    print(f"天気: その他の天気（コード: {weather_code}）")