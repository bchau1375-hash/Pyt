from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def check_weather():
    try:
        r = requests.get("http://worker-service:5001/weather")
        data = r.json()
        
        tp = data['temperature']
        st = data['status']
        loc = data['location']
        
        return f"Dự báo thời tiết tại {loc}: {tp}°C. Trạng thái: {st}."
    except:
        return "Lỗi"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)