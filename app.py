from flask import Flask

app = Flask(__name__)

sensor_data = [
    {"sensor_id": 1, "temperature": 48, "humidity": 60, "status": "CRITICAL"},
    {"sensor_id": 2, "temperature": 32, "humidity": 55, "status": "NORMAL"},
]

@app.route("/")
def home():

    html = """
    <h1>Smart Monitoring System</h1>

    <table border="1" cellpadding="10">
    <tr>
        <th>Sensor ID</th>
        <th>Temperature</th>
        <th>Humidity</th>
        <th>Status</th>
    </tr>
    """

    for s in sensor_data:
        html += f"""
        <tr>
            <td>{s['sensor_id']}</td>
            <td>{s['temperature']}</td>
            <td>{s['humidity']}</td>
            <td>{s['status']}</td>
        </tr>
        """

    html += "</table>"

    return html

if __name__ == "__main__":
    app.run(debug=True)