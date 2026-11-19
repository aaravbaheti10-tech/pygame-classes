weather = {
  "coord": {
    "lon": 10.99,
    "lat": 44.34
  },
  "weather": [
    {
      "id": 501,
      "main": "Rain",
      "description": "moderate rain",
      "icon": "10d"
    }
  ],
  "base": "stations",
  "main": {
    "temp": 298.48,
    "feels_like": 298.74,
    "temp_min": 297.56,
    "temp_max": 300.05,
    "pressure": 1015,
    "humidity": 64,
    "sea_level": 1015,
    "grnd_level": 933
  },
  "visibility": 10000,
  "wind": {
    "speed": 0.62,
    "deg": 349,
    "gust": 1.18
  },
  "rain": {
    "1h": 3.16
  },
  "clouds": {
    "all": 100
  },
  "dt": 1661870592,
  "sys": {
    "type": 2,
    "id": 2075663,
    "country": "IT",
    "sunrise": 1661834187,
    "sunset": 1661882248
  },
  "timezone": 7200,
  "id": 3163858,
  "name": "Zocca",
  "cod": 200
}
print(f"""
            area info: 
      
        city name :{weather["name"]}
        country :  {weather["sys"]["country"]}
        timezone:  {weather['timezone']}""")
print("----------------------------")
print(f"""
            temprature info:

        temprature: {weather['main']["temp"]}
        feels like: {weather['main']["feels_like"]}   
        minimum temp: {weather['main']["temp_min"]}
        maximum temp: {weather['main']["temp_max"]}
    
""")
print("----------------------------")
print(f"""
            wind info:

          wind speed: {weather["wind"]["speed"]}
          direction   : {weather["wind"]["deg"]}
          wind gust : {weather["wind"]["gust"]} """)
print("----------------------------")
print(f"          rainfall: {weather['rain']["1h"]}")
print("----------------------------")
print(f"          cloud coverage:{weather['clouds']["all"]} ")