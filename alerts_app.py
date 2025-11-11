from flask import Flask, render_template_string
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <html>
    <head>
        <title>NIDS Alerts Dashboard</title>
        <meta http-equiv="refresh" content="5">
        <style>
            body { font-family: Arial; background: #111; color: #eee; text-align: center; }
            table { margin: auto; border-collapse: collapse; width: 80%; }
            th, td { padding: 10px; border-bottom: 1px solid #444; }
            th { background-color: #c0392b; color: white; }
        </style>
    </head>
    <body>
        <h1>⚡ Mini NIDS Alerts</h1>
        <table>
            <tr><th>Time</th><th>Type</th><th>Source IP</th><th>Details</th></tr>
            {% for alert in alerts %}
                <tr>
                    <td>{{alert.timestamp}}</td>
                    <td>{{alert.type}}</td>
                    <td>{{alert.source_ip}}</td>
                    <td>{{alert.details}}</td>
                </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """, alerts=load_alerts())

def load_alerts():
    try:
        with open("alerts.json", "r") as f:
            lines = f.readlines()
        return [json.loads(line.strip()) for line in lines[-50:]]
    except FileNotFoundError:
        return []

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
