import os
from datetime import datetime
from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)
PORT = int(os.environ.get('PORT', 8080))
AUTHOR = "Dominik Długołencki"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <title>Pogoda - Zadanie 1</title>
    <style>body { font-family: Arial, sans-serif; margin: 40px; }</style>
</head>
<body>
    <h2>Sprawdź aktualną pogodę</h2>
    <form method="POST">
      <label>Kraj (np. Poland):</label><br>
      <input type="text" name="country" value="Poland" required><br><br>
      <label>Miasto (np. Lublin):</label><br>
      <input type="text" name="city" value="Lublin" required><br><br>
      <input type="submit" value="Sprawdź pogodę">
    </form>
    <hr>
    {% if weather %}
      <h3>Wynik dla: {{city}}, {{country}}</h3>
      <p><strong>Temperatura:</strong> {{weather}} °C</p>
    {% elif error %}
      <p style="color: red;">Błąd: {{ error }}</p>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_info = None
    error = None
    city = request.form.get('city') if request.method == 'POST' else None
    country = request.form.get('country') if request.method == 'POST' else None

    if request.method == 'POST' and city:
        try:
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
            geo_resp = requests.get(geo_url).json()

            if geo_resp.get('results'):
                lat = geo_resp['results'][0]['latitude']
                lon = geo_resp['results'][0]['longitude']
                weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
                w_resp = requests.get(weather_url).json()
                weather_info = w_resp['current_weather']['temperature']
            else:
                error = "Nie znaleziono takiego miasta."
        except Exception as e:
            error = "Błąd pobierania danych z API."

    return render_template_string(HTML_TEMPLATE, weather=weather_info, city=city, country=country, error=error)

@app.route('/health')
def health():
    return "OK", 200

if __name__ == '__main__':
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{now}] Autor: {AUTHOR}. Aplikacja nasłuchuje na porcie TCP: {PORT}", flush=True)
    app.run(host='0.0.0.0', port=PORT)
