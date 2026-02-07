from flask import Flask, jsonify
import platform
import socket
import datetime

app = Flask(__name__)

@app.route('/')
def info():
    return jsonify({
        "service": "System Monitor API",
        "status": "running",
        "timestamp": str(datetime.datetime.now()),
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "developer": "Temurbek"
    })

if __name__ == '__main__':
    # Слушаем все интерфейсы (0.0.0.0) — важно для Docker!
    app.run(host='0.0.0.0', port=5000)
