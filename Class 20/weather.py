weatherData = {"coord":{"lon":77.2167,"lat":28.6667},
               "weather":[{"id":800,"main":"Clear",
            "description":"clear sky","icon":"01n"}],
            "base":"stations",
            "main":{"temp":309.5,
            "feels_like":309.35,
            "temp_min":309.5,"temp_max":309.5,"pressure":1000,"humidity":28,"sea_level":1000,"grnd_level":976},"visibility":10000,
            "wind":{"speed":4.88,"deg":240,"gust":7.51},"clouds":{"all":8},"dt":1781454697,"sys":{"country":"IN","sunrise":1781394768,
            "sunset":1781444999},"timezone":19800,"id":1273294,"name":"Delhi","cod":200}
print(weatherData.keys())