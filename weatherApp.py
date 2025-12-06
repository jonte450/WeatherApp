import requests as re;
import pandas as pd;
from sklearn.model_selection import train_test_split;
from sklearn.linear_model import LinearRegression;
apiKey = '203994dbfdf7059e2004150ca7f306ee';
apiKey1 = '30d4741c779ba94c470ca1f63045390a';
userInput = input("Enter City: ");

url =  f"https://api.openweathermap.org/data/2.5/weather?q={userInput}&units=imperial&APPID={apiKey}";
weather_data = re.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={userInput}&units=imperial&APPID={apiKey}")
data = re.get(url).json();
geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={userInput}&limit=1&appid={apiKey}"
#lat = geo_url[0]['lat'];
#lon = geo_url[0]['lon'];
 
df = pd.DataFrame([{
    "temp": data["main"]["temp"],
    "humidty": data["main"]["humidity"],
    "pressure": data["main"]["pressure"],
    "wind": data["wind"]["speed"]
}]);
X = df[["humidty","pressure", "wind"]];
y = df["temp"]
model = LinearRegression();
model.fit(X,y);
#print(userInput);#
#print(weather_data.status_code);
weather = weather_data.json()['weather'][0]['main']
temp = weather_data.json()['main']['temp']
if weather_data.json()['cod'] == '404':
    print("Please give a valid city name!");
else:
    print(f"The weather in {userInput} is: {weather}")
    print(f"The temperature in {userInput} is: {temp}F")
    print(f"Temp prediction: {model.predict(X)}");
    #print(weather,temp);

