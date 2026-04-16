from flask import Flask, jsonify
import pyodbc
from datetime import date, datetime

app = Flask(__name__)

# Custom JSON serializer for dates
def json_serial(obj):
    if isinstance(obj, (date, datetime)):
        return obj.isoformat()
    return str(obj)

@app.route('/get-customers', methods=['GET'])
def get_customers():
    return jsonify([
        {"name": "Raveeha", "id": 1},
        {"name": "Test User", "id": 2}
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)