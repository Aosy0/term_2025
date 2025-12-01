import requests
from mcrcon import MCRcon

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
weather_text = "Unknown"
temp = data["current"]["temperature_2m"]

if weather_code == 0:
    print("天気: 快晴")
    weather_text = "Clear (Kaisei)"
elif weather_code <= 3:
    print("天気: 曇り")
    weather_text = "Cloudy (Kumori)"
elif 50 <= weather_code <= 69:
    print("天気: 雨")
    weather_text = "Rain (Ame)"
elif weather_code >= 95:
    print("天気: 雷雨")
    weather_text = "Thunderstorm (Raiu)"
else:
    print(f"天気: その他の天気（コード: {weather_code}）")
    weather_text = f"Other Weather (Code: {weather_code})"
    
message = f"Tokyo Weather: {weather_text}, Temp: {temp}C"
print(f"送信メッセージ: {message}") # 確認用

try:
    with MCRcon("0.0.0.0", "ngI4PAt935C&BB", port=25575) as mcr:
        resp = mcr.command(f"say {message}")
        print("送信成功！")
except Exception as e:
    print(f"接続エラー: {e}")