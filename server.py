from flask import Flask, render_template, request
from weather import get_weather_data
from waitress import serve

#Create a Flask app
app = Flask(__name__)

#route
@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/weather')
def get_weather():
    city = request.args.get('city')
    if not bool(city.strip()):
        return render_template('city-not-found.html')

    weather_data = get_weather_data(city)
    if not weather_data['cod']==200:
        return render_template('city-not-found.html')

    return render_template(
        "weather.html",
        title=weather_data["name"],
        status=weather_data["weather"][0]["description"],
        temp=f"{weather_data['main']['temp']:.1f}",
        feels_like=f"{weather_data['main']['feels_like']:.1f}"
    )

if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)