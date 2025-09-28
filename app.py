from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder='static', static_url_path='')

# Simple add function from snippet
def add(x, y):
    return x + y

@app.route('/')
def index():
    # Serve index.html from the repository root
    return send_from_directory(os.getcwd(), 'index.html')

@app.route('/add', methods=['POST'])
def add_numbers():
    data = request.get_json()
    # Retrieve numbers, treating missing third as 0
    try:
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0))
        num3_raw = data.get('num3')
        num3 = float(num3_raw) if num3_raw not in (None, '') else 0
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid input'}), 400

    # Use the add function for calculation
    sum_two = add(num1, num2)
    total = add(sum_two, num3)
    return jsonify({'sum': total})

if __name__ == '__main__':
    app.run(debug=True)