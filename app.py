import time
import random
from flask import Flask, render_template, Response, jsonify
import json

app = Flask(__name__)

# A simple simulated data source. In a real-world scenario,
# this would be replaced with actual sensor data or a database query.
def generate_solar_data():
    """Generates a dictionary of simulated solar panel data."""
    current_watts = random.uniform(100, 2500)
    efficiency = random.randint(75, 95)
    orientation = random.randint(0, 360)
    daily_kwh = random.uniform(10, 40)
    historical_data = [random.uniform(5, 50) for _ in range(7)]

    return {
        'current_watts': round(current_watts, 2),
        'efficiency': efficiency,
        'orientation': orientation,
        'daily_kwh': round(daily_kwh, 2),
        'historical_data': [round(d, 2) for d in historical_data]
    }

@app.route('/')
def index():
    """Serves the main dashboard HTML page."""
    return render_template('index.html')

@app.route('/data-stream')
def data_stream():
    """
    Streams real-time solar data to the client using Server-Sent Events (SSE).
    The JavaScript on the frontend will connect to this endpoint.
    """
    def event_stream():
        while True:
            data = generate_solar_data()
            yield f"data: {json.dumps(data)}\n\n"
            time.sleep(3) # Send new data every 3 seconds

    return Response(event_stream(), mimetype="text/event-stream")

if __name__ == '__main__':
    app.run(debug=True)