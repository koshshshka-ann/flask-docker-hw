from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'message': 'Добро пожаловать в Docker Flask приложение!',
        'status': 'success'
    })

@app.route('/info')
def info():
    return jsonify({
        'app_name': 'Flask Docker Homework',
        'version': '1.0',
        'author': 'Student Developer',
        'description': 'Тестовое приложение для изучения Docker'
    })

@app.route('/calc/<int:a>/<int:b>')
def calculate(a, b):
    return jsonify({
        'a': a,
        'b': b,
        'addition': a + b,
        'subtraction': a - b,
        'multiplication': a * b,
        'division': a / b if b != 0 else 'undefined'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
