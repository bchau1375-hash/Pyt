from flask import Flask
import random

app = Flask(__name__)

@app.route('/weather')
def get_temperature():
    temp = round(random.uniform(25.0, 35.0), 1) 
    return {
        "location": "Saigon",
        "temperature": temp,
        "unit": "Celsius",
        "status": "Sunny" if temp > 30 else "Cloudy"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)